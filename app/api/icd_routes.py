from fastapi import APIRouter, Query, HTTPException
from typing import List, Dict
import httpx

router = APIRouter()

@router.get("/search", response_model=List[Dict[str, str]])
async def search_icd10(q: str = Query(..., min_length=2, description="Search query for ICD-10 code or description")):
    """
    Search for ICD-10 codes using the external NIH ClinicalTable API.
    """
    url = "https://clinicaltables.nlm.nih.gov/api/icd10cm/v3/search"
    params = {
        "terms": q,
        "sf": "code,name"
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params, timeout=10.0)
            response.raise_for_status()
            data = response.json()
            
            # The API returns an array where index 3 contains the actual results
            # Results format: [[code1, name1], [code2, name2], ...]
            if len(data) > 3 and isinstance(data[3], list):
                raw_results = data[3]
                
                # Parse and format the results
                formatted_results = [
                    {"code": item[0], "description": item[1]}
                    for item in raw_results if len(item) >= 2
                ]
                return formatted_results
            
            return []
            
    except httpx.RequestError as e:
        raise HTTPException(status_code=503, detail=f"Error communicating with NIH ICD-10 API: {str(e)}")
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail="NIH ICD-10 API returned an error")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
