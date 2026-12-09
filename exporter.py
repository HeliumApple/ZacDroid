from pandas import DataFrame
import pandas as pd

from settings import dataFrameInfo as data

DataFrame={data.Name:[],
           data.Developper:[],
           data.DevCountry:[],
           data.YearPublished:[],
           data.NbrDownload:[],
           data.StarCount:[],
           data.Category:[],
           data.ESRBGrade:[],
           data.RewardedAds:[],
           data.InterstitialAds:[],
           data.Offerwall:[],
           data.ConsummableMicrotransaction:[],
           data.PermanentMicrotransaction:[],
           data.Subscription:[],
           data.MinPrice:[],
           data.MaxPrice:[],
           data.Leaderboard:[],
           data.PushNotification:[]
           }


def export(application_list,file):
    for count in range(0,len(application_list)):
        DataFrame[data.Name].append(application_list[count].name)
        DataFrame[data.Developper].append(application_list[count].developer)
        DataFrame[data.DevCountry].append(application_list[count].developerCountry)
        DataFrame[data.YearPublished].append(application_list[count].publicationYear)
        DataFrame[data.NbrDownload].append(application_list[count].Downloads)
        DataFrame[data.StarCount].append(application_list[count].Note)
        DataFrame[data.Category].append(application_list[count].category)
        DataFrame[data.ESRBGrade].append(application_list[count].ESRB)
        DataFrame[data.RewardedAds].append(application_list[count].rewardedAds)
        DataFrame[data.InterstitialAds].append(application_list[count].interstitialAds)
        DataFrame[data.Offerwall].append(application_list[count].offerwall)
        DataFrame[data.ConsummableMicrotransaction].append(application_list[count].consummableIAP)
        DataFrame[data.PermanentMicrotransaction].append(application_list[count].permanentIAP)
        DataFrame[data.Subscription].append(application_list[count].subIAP)
        DataFrame[data.MinPrice].append(application_list[count].iap_minPrice)
        DataFrame[data.MaxPrice].append(application_list[count].iap_maxPrice)
        DataFrame[data.Leaderboard].append(application_list[count].leaderboard)
        DataFrame[data.PushNotification].append(application_list[count].push_notification)
    df = pd.DataFrame(DataFrame)
    df.to_excel(file, index=False)



