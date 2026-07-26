from fastapi import FastAPI,Path,HTTPException,Query
from fastapi.responses import JSONResponse
import json
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal,Optional

app=FastAPI()

class Patient(BaseModel):
   id:Annotated[int,Field(...,description='id of the patient',examples=[1])]
   name:Annotated[str,Field(...,description='Name of the patients')]
   city:Annotated[str,Field(...,description='City name from where the patient belong')]
   age:Annotated[int,Field(...,description="Age of the patients",example=24)]
   gender:Annotated[Literal['male','female','others'],Field(...,description='Gender of the patient')]
   height:Annotated[float,Field(...,gt=0,description='Height of the patient in mtrs')]
   weight:Annotated[float,Field(..., gt=0,description='Weight of the patient in kgs')]

   @computed_field
   @property
   def bmi(self)->float:
      bmi=round(self.weight/(self.height**2),2)
      return bmi
   @computed_field
   @property
   def verdict(self)->str:
      if self.bmi<18.5:
         return 'Underweight'
      elif self.bmi<25:
         return 'Normal'
      elif self.bmi<30:
          return 'Normal'
      else:
         return 'Obese'
class PatientUpdate(BaseModel):
   name:Annotated[Optional[str],Field(default=None)]   
   city:Annotated[Optional[str],Field(default=None)]
   age:Annotated[Optional[int],Field(default=None,gt=0)]
   gender:Annotated[Optional[Literal['male','female','others']],Field(default=None)]
   height:Annotated[Optional[float],Field(default=None,gt=0)]
   weight:Annotated[Optional[float],Field(default=None,gt=0)]
def load_data():
  with open("patients.json",'r') as f:
    data=json.load(f)
  return data  

@app.get("/")
def hello():
  return { 'message':"Patient Management System Api"}


@app.get("/about")
def about():
  return {'message':'A fully functional API to manage your patient records'}

@app.get('/view')
def view():
  data=load_data()
  return data


@app.get("/patient/{patient_id}")
def view_patient(patient_id: int =Path(...,description='Id of the patients',examples=[1])):
    data = load_data()

    for patient in data["patients"]:
        if patient["id"] == patient_id:
            return patient

    raise HTTPException(status_code=404,detail='Patient not found')
@app.get('/sort')
def sort_patients(sort_by:str=Query(...,description="Sort on the basis of height ,weight or bmi"),
                  order:str=Query('asc',description="sort in ascending or descending")):
     valid_fields=["height","weight","bmi"]
      
     if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f'invalid order{valid_fields}')
     if order not in ['asc','desc']:
         raise HTTPException(status_code=400,detail=f'invalid order')
     data=load_data()
     sort_order=True if order=='desc' else False
     sorted_data = sorted(
        data["patients"],
        key=lambda x: x.get(sort_by, 0),
        reverse=sort_order
    )

     return sorted_data
@app.post("/create")
def create_patient(patient:Patient):
  #load the existing data
   data=load_data()
   print(data)

  #check if the patient already exists
   for patients in data['patients']:
      if patients['id'] ==patient.id:
         raise HTTPException(status_code=400,detail='Patient already exists')
    # Convert Pydantic model to dictionary
   new_patient=patient.model_dump()
   data['patients'].append(new_patient)
    # Save updated data back to JSON file
   with open('patients.json','w') as f:
     json.dump(data,f,indent=2)
   return JSONResponse(status_code=201,content={'message':'Patient created successfully'})

#endpoint for update
@app.put('/edit/{patient_id}')
def update_Patient_data(patient_id:int,patient_update:PatientUpdate):
   data=load_data()

   # search the index of the patient
   for index,existing_patient in enumerate (data['patients']):
     if existing_patient['id']==patient_id:

     #get only the fields sent by the client
       updated_patient_info=patient_update.model_dump(exclude_unset=True) 

     #update only the required fields
       for key,value in updated_patient_info.items():
        existing_patient[key]=value

     #Recreate the Patient pydantic object so that the Bmi and verdict will be recalculated
       update_Patient =Patient(**existing_patient)  


     #convert back to dictionary
       data['patients'][index]=update_Patient.model_dump()


       with open("patients.json",'w') as f:
        json.dump(data,f,indent=2)
       return JSONResponse(
          status_code=200,
          content={'message':'Patient created successfully'}
     )
   raise HTTPException(
      status_code=404,
      detail='Patient not found'
   )   



#delete endpoints

@app.delete("/delete/{patient_id}")
def delete_patient(patient_id:int):
   data=load_data()

   for i ,patient in enumerate(data['patients']):
      if patient['id']==patient_id:
        data['patients'].pop(i)

        with open('patients.json','w') as f:
           json.dump(data,f,indent=2)

        return JSONResponse(
           status_code=200,
           content={'message':'patient delete successfully'}

        )    
   raise HTTPException(
      status_code=404,
      detail='Patient not found'
   )