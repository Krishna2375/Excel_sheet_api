from fastapi import FastAPI,UploadFile,File,Depends
import pandas as pd 
from sqlalchemy.orm import Session
from . import model,database

app = FastAPI()

model.Base.metadata.create_all(bind=database.engine)

@app.post("/upload-file")
async def upload_file (file: UploadFile=File(...),db:Session=Depends(database.get_db)):
    contents = await file.read()
    with open ("temp.xlsx", "wb") as f :
        f.write(contents)

    df = pd.read_excel("temp.xlsx")

    for _, row in df.iterrows():
        user = model.excel_data_table(
            name = row["name"],
            age = row["age"],
            email = row["email"],
            mobile_no = row["mobile_no"]
        )
        db.add(user)
    
    db.commit()

    return {"message":"Update To Database Successfully."}