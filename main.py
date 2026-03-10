import pandas as pd
import numpy as np

Data={
    "Name":["Liam","Owen","Carlos","Roy","Miachel","Kingsley","Moxie","Annabel","Connor","Riley"],
    "Grade":[8,7,8,8,7,8,8,8,8,8],
}

Label=[1,2,3,4,5,6,7,8,9,10]
Data_Frame=pd.DataFrame(Data,index=Label)
print(Data_Frame)
print("Data Summary:")
Data_Frame.info()
