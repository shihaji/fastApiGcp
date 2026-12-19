from pydantic import BaseModel,Field, computed_field,field_validator

from typing import Annotated,Literal
from util.cities import tier_1_cities,tier_2_cities

class UserInput(BaseModel):
    age: Annotated[int,Field(...,gt=0,lt=100,description="User Age")]
    weight: Annotated[float,Field(...,gt=0,lt=150,description="User Weight")]
    height:Annotated[float,Field(...,gt=0,lt=2.5,description="User Height")]
    income_lpa:Annotated[float,Field(...,gt=0,description="User Income LPA")]
    smoker:Annotated[bool,Field(...,description="User smoker or not")]
    city:Annotated[str,Field(...,description="User city")]
    occupation:Annotated[Literal["retired",'freelancer',"student","government_job","business_owner","unemployed","private_job"],Field(...,description="User occupation")]

    @field_validator("city")
    @classmethod
    def normalize_city(cls,value:str)->str:
        value=value.strip().title()
        return value

    @computed_field
    @property
    def bmi(self)->float:
        return self.weight/(self.height**2)

    @computed_field
    @property
    def lifestyle_risk(self)->str:
        if self.smoker and self.bmi>30:
            return "high"
        elif self.smoker and self.bmi>27:
            return "medium"
        else:
            return "low"

    @computed_field
    @property
    def age_group(self)->str:
        if self.age<25:
            return "young"
        elif self.age<45:
            return "adult"
        elif self.age<60:
            return "middle_aged"
        else:
            return "senior"


    @computed_field
    @property
    def city_tier(self)->int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3





