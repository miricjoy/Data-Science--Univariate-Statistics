class statistics():
    def QuanQual(dataset):
        quan=[]
        qual=[]
        for i in dataset.columns:
            #print(i)
            if dataset[i].dtypes=='O':
                qual.append(i)
            else:
                quan.append(i)
        return quan,qual


    def FrequencyTable(columnname,dataset):
        import pandas as pd
        
        FreqTable=pd.DataFrame(columns=["unique_values","frequency",
                                        "relative_frequency","cumulative_frequency"])
        FreqTable["unique_values"]=dataset[columnname].value_counts().index
        FreqTable["frequency"]=dataset[columnname].value_counts().values
        u=dataset[columnname].nunique()
        FreqTable["relative_frequency"]=FreqTable["frequency"]/dataset[columnname].nunique()
        FreqTable["cumulative_frequency"]=FreqTable["relative_frequency"].cumsum()
        return FreqTable,u

    def univariate(dataset,quan):
        import pandas as pd 
        import numpy as np
        descriptive=pd.DataFrame(index=["mean","median","mode","MIN:0%","Q1:25%","Q2:50%","Q3:75%",
                                 "99%","MAX:100%","IQR","1.5 rule",
                                    "Lesser","Greater","skew","kurtosis","sd","var"],columns=quan)
        
        for i in quan:
            #print(i)
            descriptive.loc["mean",i]=dataset[i].mean()
            descriptive.loc["median",i]=dataset[i].median()
            descriptive.loc["mode",i]=dataset[i].mode()[0]
            descriptive.loc["MIN:0%",i]=dataset[i].min()
            #descriptive[i]["Q1:25%"]=np.percentile(dataset[i],25)
            descriptive.loc["Q1:25%",i]=dataset.describe()[i]["25%"]
            descriptive.loc["Q2:50%",i]=np.nanpercentile(dataset[i],50)
            descriptive.loc["Q3:75%"]=np.nanpercentile(dataset[i],75)
            descriptive.loc["99%",i]=np.nanpercentile(dataset[i],99)
            descriptive.loc["MAX:100%",i]=dataset[i].max()
            descriptive.loc["IQR",i]=descriptive[i]["Q3:75%"]-descriptive[i]["Q1:25%"]
            descriptive.loc["1.5 rule",i]=1.5*descriptive.loc["IQR",i]
            descriptive.loc["Lesser",i]=descriptive[i]["Q1:25%"]-descriptive.loc["1.5 rule",i]
            descriptive.loc["Greater",i]=descriptive[i]["Q3:75%"]+descriptive.loc["1.5 rule",i]
            descriptive.loc["skew",i]=dataset[i].skew()
            descriptive.loc["kurtosis",i]=dataset[i].kurtosis()
            descriptive.loc["sd",i]=dataset[i].std()
            descriptive.loc["var",i]=dataset[i].var()
        return descriptive
    