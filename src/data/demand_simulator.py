import random
import pandas as pd
import time

def generate_booking_request(n=10):
    data=[]
    for i in range(n):
        data.append({
            "request_id":i,
            "timestamp": time.strftime('%Y-%m-%d %H:%M:%S'),
            "demand_index": round(random.uniform(0.5,1.5),2)
        })
        return pd.DataFrame(data)
    
if __name__=="__main__":
    df=generate_booking_request(5)
    print("synthetic request generated!")
    print(df)