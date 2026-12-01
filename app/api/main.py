from fastapi import FastAPI, APIRouter, HTTPException
from pydantic import BaseModel


app = FastAPI( 
    title = "Product Order API" , 
    description = "This Application is used to manage product and orders with kafka ", 
    version = "1.0.0" 
)  

router = APIRouter() 


class HealthCheckResponse(BaseModel): 
   message : str = "API is healthy and running"  
   success : bool = True

@router.get("/health" , tags = ["Health Check"] , response_model = HealthCheckResponse) 
async def health_check():  
    try: 
      return {"success" : True , "message" : "API is healthy and running"} 
    except Exception as e : 
       raise HTTPException( 
          status_code = 500 , 
          detail=f"API health check failed: {str(e)}"
       )  
   
app.include_router(router)


