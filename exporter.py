from pandas import DataFrame
import pandas as pd

import settings

DataFrame={settings.dataFrameInfo.Name:[],
           settings.dataFrameInfo.Developper:[],
           settings.dataFrameInfo.DevCountry:[],
           settings.dataFrameInfo.YearPublished:[],
           settings.dataFrameInfo.NbrDownload:[],
           settings.dataFrameInfo.StarCount:[],
           settings.dataFrameInfo.Category:[],
           settings.dataFrameInfo.ESRBGrade:[],
           settings.dataFrameInfo.RewardedAds:[],
           settings.dataFrameInfo.InterstitialAds:[],
           settings.dataFrameInfo.Offerwall:[],
           settings.dataFrameInfo.ConsummableMicrotransaction:[],
           settings.dataFrameInfo.PermanentMicrotransaction:[],
           settings.dataFrameInfo.Subscription:[],
           settings.dataFrameInfo.MinPrice:[],
           settings.dataFrameInfo.MaxPrice:[],
           settings.dataFrameInfo.Leaderboard:[],
           settings.dataFrameInfo.PushNotification:[]
           }


def export(application_list,file):
    #TODO: protect against different list length
    for count in range(0,len(application_list)):
        DataFrame[settings.dataFrameInfo.Name].append(application_list[count].name)
        DataFrame[settings.dataFrameInfo.Developper].append(application_list[count].developer)
        DataFrame[settings.dataFrameInfo.DevCountry].append(application_list[count].developerCountry)
        DataFrame[settings.dataFrameInfo.YearPublished].append(application_list[count].publicationYear)
        DataFrame[settings.dataFrameInfo.NbrDownload].append(application_list[count].Downloads)
        DataFrame[settings.dataFrameInfo.StarCount].append(application_list[count].Note)
        DataFrame[settings.dataFrameInfo.Category].append(application_list[count].category)
        DataFrame[settings.dataFrameInfo.ESRBGrade].append(application_list[count].ESRB)
        DataFrame[settings.dataFrameInfo.RewardedAds].append(application_list[count].rewardedAds)
        DataFrame[settings.dataFrameInfo.InterstitialAds].append(application_list[count].interstitialAds)
        DataFrame[settings.dataFrameInfo.Offerwall].append(application_list[count].offerwall)
        DataFrame[settings.dataFrameInfo.ConsummableMicrotransaction].append(application_list[count].consummableIAP)
        DataFrame[settings.dataFrameInfo.PermanentMicrotransaction].append(application_list[count].permanentIAP)
        DataFrame[settings.dataFrameInfo.Subscription].append(application_list[count].subIAP)
        DataFrame[settings.dataFrameInfo.MinPrice].append(application_list[count].iap_minPrice)
        DataFrame[settings.dataFrameInfo.MaxPrice].append(application_list[count].iap_maxPrice)
        DataFrame[settings.dataFrameInfo.Leaderboard].append(application_list[count].leaderboard)
        DataFrame[settings.dataFrameInfo.PushNotification].append(application_list[count].push_notification)
    df = pd.DataFrame(DataFrame)
    df.to_excel(file, index=False)



