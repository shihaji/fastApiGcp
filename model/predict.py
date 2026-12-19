import pickle
import pandas as pd
from schema.user_input import UserInput

with open("model/modell.pkl","rb") as f:
    model=pickle.load(f)

class_labels=model.classes_.tolist()

def predict_output(data:UserInput):
    input_df=pd.DataFrame([{
        "bmi":data.bmi,
        "age_group":data.age_group,
        "lifestyle_risk":data.lifestyle_risk,
        "city_tier":data.city_tier,
        "income_lpa":data.income_lpa,
        "occupation":data.occupation

    }])
    predicted_class=model.predict(input_df)[0]
    print(predicted_class)

    probability=model.predict_proba(input_df)[0]
    print(probability)

    confidence=max(probability)
    class_probs=dict(zip(class_labels,map(lambda p:round(p,4),probability)))

    return{
        "predicted_category":predicted_class,
        "confidence":round(confidence,4),
        "class_probabilities":class_probs
    }