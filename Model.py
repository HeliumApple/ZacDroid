import concurrent.futures #abc
import json
import os
import re
import time
from collections import defaultdict
from contextlib import contextmanager
import loguru

from google_play_scraper import app

import Truths_final
import application

from concurrent.futures import as_completed

import settings

def strToBool(string):
	"""convert string value to boolean type
	 ARGS: string value(must be "true" or "false", case insensitive)
	 return boolean value
	 """
	if(string.lower()=="true"):
		return True
	else:
		return False

def loadTranslation(filename,mode):
	"""
	load translation file
	:param filename: path of the file used for translation
		file format: one application per line, formatted as :
			id,name
	:param mode: 0 or 1
	:return: dictionary which key depend on the mode
	mode 0: key is the application's id and value is the application's name
	mode 1: key is the application's name and value is the application's id
	"""
	Names={}
	with open(filename,encoding="utf-8") as file:
		for line in file:
			tempo=line.split(",")
			key=tempo.pop(0)
			val = ",".join(tempo)
			key=key.strip()
			val=val.strip()
			if mode==0:
				Names[key]=val
			elif mode==1:
				Names[val]=key
	return Names


def GetStoreInfo(application):
	"""
		get some informations present on the Google play Store
		Arg:
			application: application objet with an id value
		return:
			same application objet with relevant values
	"""
	try:
		infos = app(application.id)
	except:
		print("Couldn't find",application.id)
		application.Title=application.id
		return 0

	if(infos[settings.googlePlayScrapperSettings.developer] is not None):
		application.developer = infos[settings.googlePlayScrapperSettings.developer]
	if(infos[settings.googlePlayScrapperSettings.released] is not None):
		application.publicationYear = infos[settings.googlePlayScrapperSettings.released][-4:]
	else:
		application.publicationYear = -1

	if(infos[settings.googlePlayScrapperSettings.realInstalls] is not None):
		application.Downloads = str(infos[settings.googlePlayScrapperSettings.realInstalls])

	if(infos[settings.googlePlayScrapperSettings.score] is not None):
		application.Note = str(infos[settings.googlePlayScrapperSettings.score])

	if(infos[settings.googlePlayScrapperSettings.genre] is not None):
		application.category = infos[settings.googlePlayScrapperSettings.genre]

	if(infos[settings.googlePlayScrapperSettings.score] is not None):
		application.ESRB = infos[settings.googlePlayScrapperSettings.score]

	if(infos[settings.googlePlayScrapperSettings.title] is not None):
		application.Title=infos[settings.googlePlayScrapperSettings.title]

	prices = infos[settings.googlePlayScrapperSettings.inAppProductPrice]

	if(prices is not None):
		prices = prices.split()
		minprice=prices[0][1:]
		while "," in minprice: minprice.remove(",")
		application.iap_minPrice=float(minprice)
		if (len(prices) > 3):
			maxprice=prices[2][1:]
			maxprice=maxprice.replace(",","")
			application.iap_maxPrice = float(maxprice)
		else:
			application.iap_maxPrice = application.iap_minPrice
	privacy_policy = infos["privacyPolicy"]
	if(privacy_policy is not None):
		if (len(privacy_policy) > 0):
			application.PrivacyPolicy = True
	return 1

def getContext(i,fileLines,width):
	"""
	get the context around a given line of a file
	:param i: the index of the concerned line
	:param fileLines: list containing the lines of a file
	:param width: how many lines of code around the specified line will be returned
	:return: a string of the lines before and after the concerned line
	"""
	context=""
	if i>width and i<(len(fileLines)-width):
		for l in range(i-width,i+width):
			context=context+fileLines[l]

	return context


file_count=0
file_done=0
threshold=0

jadx = True

@contextmanager
def loguru_disable(name):
	# TODO: check if necessary with modified androguard library and add documentation
	# disable some logging stuff
    loguru.logger.disable(name)
    try:
        yield
    finally:
        loguru.logger.enable(name)


# @loguru_disable("androguard")
# def test(name):
# 	q, w, es = AnalyzeAPK(name)
# 	return q, w, es

#(change if required) interstitial ads

#format for this one: precision/recall, shown below the pattern
# test1="onInterstitialDisplayed" #Facebook audience network
# #1.0/0.099
# test2="InterstitialAd.load" #google
# #0.71/1.0
# test3="ShowInterstitialAd" #unity(ish? from google?)
# #0.868/0.831
# test4="MaxInterstitialAd" #applovin
# #0.922/0.831
# test5="showInterstitial" #ironsource
# #0.676/1.0
# test6="import com.vungle.ads.InterstitialAd" #vungle
# #0.808/0.296
# test7="getmaxadcount"
# #0.921/0.817
# test8="getmaxpreloadedadcount"
# #0.921/0.817

sku_pattern = re.compile(r'["\']([\w\d._-]+)["\']')  # matches strings
subs_type_pattern_sku = re.compile(r'BillingClient\.SkuType\.SUBS|"subs"')
inapp_type_pattern_sku = re.compile(r'BillingClient\.SkuType\.INAPP|"inapp"')
consume_pattern_sku = re.compile(r'consumeAsync\s*\(')
persist_pattern_sku = re.compile(r'putBoolean|putString|save|prefs\.edit\(\)')


test1=settings.AnalysisPatterns.test1
test2=settings.AnalysisPatterns.test2
test3=settings.AnalysisPatterns.test3
test4=settings.AnalysisPatterns.test4
test5=settings.AnalysisPatterns.test5
test6=settings.AnalysisPatterns.test6
test7=settings.AnalysisPatterns.test7
test8=settings.AnalysisPatterns.test8
test9=settings.AnalysisPatterns.test9
test10=settings.AnalysisPatterns.test10
test11=settings.AnalysisPatterns.test11
test12=settings.AnalysisPatterns.test12
test13=settings.AnalysisPatterns.test13
test14=settings.AnalysisPatterns.test14
test15=settings.AnalysisPatterns.test15
test16=settings.AnalysisPatterns.test16
test17=settings.AnalysisPatterns.test17
test18=settings.AnalysisPatterns.test18
test19=settings.AnalysisPatterns.test19
test20=settings.AnalysisPatterns.test20
test21=settings.AnalysisPatterns.test21
test22=settings.AnalysisPatterns.test22
test23=settings.AnalysisPatterns.test23
test24=settings.AnalysisPatterns.test24

test_one = re.compile(test1, re.IGNORECASE)
test_two = re.compile(test2, re.IGNORECASE)
test_three = re.compile(test3, re.IGNORECASE)
test_four = re.compile(test4, re.IGNORECASE)
test_five = re.compile(test5, re.IGNORECASE)
test_six = re.compile(test6, re.IGNORECASE)
test_seven = re.compile(test7,re.IGNORECASE)
test_eight = re.compile(test8,re.IGNORECASE)
test_nine = re.compile(test9, re.IGNORECASE)
test_ten = re.compile(test10, re.IGNORECASE)
test_eleven = re.compile(test11, re.IGNORECASE)
test_twelve = re.compile(test12, re.IGNORECASE)
test_thirteen = re.compile(test13, re.IGNORECASE)
test_fourteen = re.compile(test14, re.IGNORECASE)
test_fifteen = re.compile(test15,re.IGNORECASE)
test_sixteen = re.compile(test16,re.IGNORECASE)
test_seventeen = re.compile(test17, re.IGNORECASE)
test_eigteen = re.compile(test18, re.IGNORECASE)
test_nineteen = re.compile(test19, re.IGNORECASE)
test_twenty = re.compile(test20, re.IGNORECASE)
test_twentyone = re.compile(test21, re.IGNORECASE)
test_twentytwo = re.compile(test22, re.IGNORECASE)
test_twentrythree = re.compile(test23,re.IGNORECASE)
test_twentyfour = re.compile(test24,re.IGNORECASE)

consummablePattern = re.compile(settings.AnalysisPatterns.consummable)
permanentPattern = re.compile(settings.AnalysisPatterns.permanentPattern)
subPattern = re.compile(settings.AnalysisPatterns.subPattern)
rewardedPattern = re.compile(settings.AnalysisPatterns.rewardedPattern)
InterPattern = re.compile(settings.AnalysisPatterns.InterPattern)
removeAdPattern = re.compile(settings.AnalysisPatterns.removeAdPattern)
nativeAdsPattern = re.compile(settings.AnalysisPatterns.nativeAdsPattern)
pushNotificationPattern = re.compile(settings.AnalysisPatterns.pushNotificationPattern)
leaderboardPattern = re.compile(settings.AnalysisPatterns.leaderboardPattern)
offerwallPattern=re.compile(settings.AnalysisPatterns.offerwallPattern)



@loguru_disable("androguard")
class Model:

	"""dictionary indicating the colors to be used in the graphic output depending on the value"""
	colors={
		False:"red",
		True:"green",
		3:"#fff" #others
	}


	list_applis=[]

	list_Truths={}

	""""Load the dataset of manually analyzed applications"""
	reals=Truths_final.Truth_final()
	list_truths_two=reals.loadTruth_final(settings.dataset.fileName)
	final_Truth = reals.getTruths_final()
	list_Truths = final_Truth



	def getOtherApp(self,app):
		"""
		get the corresponding corresponding manually analyzed app

		:param app: application object, typically one resulting from the automated analysis
		:return: application object taken from list_Truths and containing the true values
		"""
		exist=False

		if (app.Title in self.list_Truths):
			exist = True
		elif (app.id in self.translation):
			app.Title = self.translation[app.id]
			if (app.Title in self.list_Truths):
				exist = True
			else:
				print(app.Title, "was never found.")

		if (exist):
			return self.list_Truths[app.Title]
		else:
			print(app.Title,"was not found, id is:",app.id)
			return None

	def __init__(self):
		self.listApplis=[]
		self.translation = loadTranslation(settings.translation.translationFile, mode=0)
		self.translation_name_to_id = loadTranslation(settings.translation.translationFile,mode=1)

	def getApplis(self):
		return self.list_applis

	def apps(self):
		return self.listApplis


#TODO: check if those gets can be used with getOtherApp
	def getGeneral(self):
		"""
		return the general data of the applications
		:return: the data
		"""
		general=[[], [], [], [], [], [], [], []]
		title=""
		for count in range(0,len(self.list_applis)):
			curr=self.list_applis[count].getData()["general"]
			general[0].append(curr[0]) #Name of the application
			general[1].append(curr[1])
			general[2].append(curr[2])
			general[3].append(curr[3])
			general[4].append(curr[4])
			general[5].append(curr[5])
			general[6].append(curr[6])
			general[7].append(curr[7])


		return general


	def getSocial(self):
		"""
		return the social data of the applications, include the comparison data
		:return:the data
		"""
		social=[[],[]]
		for count in range(0,len(self.list_applis)):
			tested=[]
			title=""
			exist=False
			curr=self.list_applis[count].getData()["social"]
			if(self.list_applis[count].Title in self.list_Truths):
				title=self.list_applis[count].Title
				exist=True
			elif(self.list_applis[count].id in self.translation):
				# if not found in list_Truths, try to look in the translation
				# Can happen in case of eg: mismatch between retrieved name
				title=self.translation[self.list_applis[count].id]
				exist=True
			else:
				exist=False #app never found
			if(exist):
				res = self.list_Truths[title]
				comp = self.list_applis[count].getComparision(res)
				tested.append(comp["social"][0])
				social[0].append([curr[0], self.colors[3]])
				social[1].append([curr[1], self.colors[tested[0]]])

			else:
				social[0].append([curr[0],self.colors[3]])
				social[1].append([curr[1], self.colors[3]])


		return social

	def calcPrecision(self,resultat):
		if(resultat[1]+resultat[3]==0):
			precision=-1
		else:
			precision= resultat[1] / (resultat[1] + resultat[3])
		return precision

	def calcRappel(self,resultats):
		if (resultats[1] + resultats[2] == 0):
			rappel = -1
		else:
			rappel = resultats[1] / (resultats[1] + resultats[2])
		return rappel


	def get_data_export(self):
		"""
		return the data's json
		:return: string
		"""
		jsonData="{\"apps\":["
		for app in self.list_applis:
			x=("{"
			f'"UseUnity": "{str(app.UseUnity)}",'
			f'"Title" : "{str(app.Title)}",'
			f'"shownDeveloper" : "{str(app.shownDeveloper)}",'
			f'"developer" : "{str(app.developer)}",'
			f'"developerCountry" : "{str(app.developerCountry)}",'
			f'"publicationYear" : "{str(app.publicationYear)}",'
			f'"Downloads" : "{str(app.Downloads)}",'
			f'"Note" : "{str(app.Note)}",'
			f'"category" : "{str(app.category)}",'
			f'"ESRB" : "{str(app.ESRB)}",'
			f'"TeacherApproved" : "{str(app.TeacherApproved)}",'
			f'"iap_minPrice" : "{str(app.iap_minPrice)}",'
			f'"iap_maxPrice" : "{str(app.iap_maxPrice)}",'
			f'"PrivacyPolicy" : "{str(app.PrivacyPolicy)}",'

			f'"id" : "{str(app.id)}",'
			f'"consummableIAP" : "{str(app.consummableIAP)}",'
			f'"permanentIAP" : "{str(app.permanentIAP)}",'
			f'"subIAP" : "{str(app.subIAP)}",'

			f'"rewardedAds" : "{str(app.rewardedAds)}",'
			f'"interstitialAds" : "{str(app.interstitialAds)}",'
			f'"offerwall" : "{str(app.offerwall)}",'
			f'"nativeAds" : "{str(app.nativeAds)}",'
			f'"interactiveAds" : "{str(app.interactiveAds)}",'

			f'"push_notification" : "{str(app.push_notification)}",'

			f'"leaderboard" : "{str(app.leaderboard)}",'

			f'"removeAds" : "{str(app.removeAds)}",'

			f'"dateTest" : "{str(app.dateTest)}",'
			f'"recent" : "{str(app.recent)}",'

			f'"version" : "{str(app.version)}",'

			f'"url" : "{str(app.url)}",'
			f'"indicated_id" : "{str(app.indicated_id)}",'
			f'"test1" : "{str(app.test1)}",'
			f'"test2" : "{str(app.test2)}",'
			f'"test3" : "{str(app.test3)}",'
			f'"test4" : "{str(app.test4)}",'
			f'"test5" : "{str(app.test5)}",'
			f'"test6" : "{str(app.test6)}",'
			f'"test7" : "{str(app.test7)}",'
			f'"test8" : "{str(app.test8)}",'

			f'"test9" : "{str(app.test9)}",'
			f'"test10" : "{str(app.test10)}",'
			f'"test11" : "{str(app.test11)}",'
			f'"test12" : "{str(app.test12)}",'
			f'"test13" : "{str(app.test13)}",'
			f'"test14" : "{str(app.test14)}",'
			f'"test15" : "{str(app.test15)}",'
			f'"test16" : "{str(app.test16)}",'

			f'"test17" : "{str(app.test17)}",'
			f'"test18" : "{str(app.test18)}",'
			f'"test19" : "{str(app.test19)}",'
			f'"test20" : "{str(app.test20)}",'
			f'"test21" : "{str(app.test21)}",'
			f'"test22" : "{str(app.test22)}",'
			f'"test23" : "{str(app.test23)}",'
			f'"test24" : "{str(app.test24)}",'
			f'"NotifPerm" : "{str(app.NotifPerm)}"')
			jsonData = jsonData + f'{x}'+"},"
		jsonData=jsonData[:-1]
		jsonData = jsonData + "]}"
		self.list_applis=[]
		return jsonData

	def get_data_import(self,importation):
		"""
		Import the data from a json file
		:param importation: json file
		:return: nothing
		"""
		data=json.loads(importation)
		for applications in data['apps']:
			appli=application.application()
			appli.UseUnity = applications['UseUnity']

			appli.Title = applications['Title']

			appli.shownDeveloper = applications['shownDeveloper']
			appli.developer = applications['developer']
			appli.developerCountry = applications['developerCountry']
			appli.publicationYear = str(applications['publicationYear'])
			appli.Downloads = applications['Downloads']
			appli.Note = applications['Note']
			appli.category = applications['category']
			appli.ESRB = applications['ESRB']
			appli.TeacherApproved = applications['TeacherApproved']
			appli.iap_minPrice = float(applications['iap_minPrice'])
			appli.iap_maxPrice = float(applications['iap_maxPrice'])

			appli.PrivacyPolicy = bool(applications['PrivacyPolicy'])

			appli.id = applications['id']
			#TODO: check this
			appli.name = "ABCD"
			appli.consummableIAP = strToBool(applications['consummableIAP'])
			appli.permanentIAP = strToBool(applications['permanentIAP'])
			appli.subIAP = strToBool(applications['subIAP'])

			appli.rewardedAds = strToBool(applications['rewardedAds'])
			appli.interstitialAds = strToBool(applications['interstitialAds'])
			appli.offerwall = strToBool(applications['offerwall'])
			appli.nativeAds = strToBool(applications['nativeAds'])
			appli.interactiveAds = strToBool(applications['interactiveAds'])

			appli.push_notification = strToBool(applications['push_notification'])

			appli.leaderboard = strToBool(applications['leaderboard'])

			appli.removeAds = strToBool(applications['removeAds'])

			appli.dateTest = applications['dateTest']
			appli.recent = str(applications['recent'])

			appli.version = applications['version']

			appli.url = ""
			appli.indicated_id = applications['indicated_id']
			appli.test1 = strToBool(applications['test1'])
			appli.test2 = strToBool(applications['test2'])
			appli.test3 = strToBool(applications['test3'])
			appli.test4 = strToBool(applications['test4'])
			appli.test5 = strToBool(applications['test5'])
			appli.test6 = strToBool(applications['test6'])
			appli.test7 = strToBool(applications['test7'])
			appli.test8 = strToBool(applications['test8'])

			appli.test9 = strToBool(applications['test9'])
			appli.test10 = strToBool(applications['test10'])
			appli.test11 = strToBool(applications['test11'])
			appli.test12 = strToBool(applications['test12'])
			appli.test13 = strToBool(applications['test13'])
			appli.test14 = strToBool(applications['test14'])
			appli.test15 = strToBool(applications['test15'])
			appli.test16 = strToBool(applications['test16'])

			appli.test17 = strToBool(applications['test17'])
			appli.test18 = strToBool(applications['test18'])
			appli.test19 = strToBool(applications['test19'])
			appli.test20 = strToBool(applications['test20'])
			appli.test21 = strToBool(applications['test21'])
			appli.test22 = strToBool(applications['test22'])
			appli.test23 = strToBool(applications['test23'])
			appli.test24 = strToBool(applications['test24'])
			self.list_applis.append(appli)


	def getIAP(self):
		"""
		return the microtransaction data of the applications, include the comparison data
		:return:the data
		"""
		iap = [[], [], [], [], []]
		for count in range(0, len(self.list_applis)):
			tested=[]
			title=""
			exist=False
			curr=self.list_applis[count].getData()[settings.DataSettings.IAP]
			if(self.list_applis[count].Title in self.list_Truths):
				title=self.list_applis[count].Title
			elif(self.list_applis[count].id in self.translation):
				title=self.translation[self.list_applis[count].id]

			if(title in self.list_Truths):
				exist=True
			else:
				exist=False
				print("Doesn't exist:",title)

			if(exist):
				res = self.list_Truths[title]
				comp = self.list_applis[count].getComparision(res)
				tested.append(comp[settings.DataSettings.IAP][0])
				tested.append(comp[settings.DataSettings.IAP][1])
				tested.append(comp[settings.DataSettings.IAP][2])
				tested.append(comp[settings.DataSettings.IAP][3])
				iap[0].append([curr[0], self.colors[3]])
				iap[1].append([curr[1], self.colors[tested[0]]])
				iap[2].append([curr[2], self.colors[tested[1]]])
				iap[3].append([curr[3], self.colors[tested[2]]])
				iap[4].append([curr[4], self.colors[tested[3]]])

			else:
				iap[0].append([curr[0], self.colors[3]])
				iap[1].append([curr[1], self.colors[3]])
				iap[2].append([curr[2], self.colors[3]])
				iap[3].append([curr[3], self.colors[3]])
				iap[4].append([curr[4], self.colors[3]])
		return iap

	def getTest(self):
		"""
		return the test1 data of the applications, include the comparison data
		:return:the data
		"""
		test = [[], [], [], [],[],[],[],[],[]]
		for count in range(0, len(self.list_applis)):
			tested = []
			exist = False
			title=""
			curr = self.list_applis[count].getData()[settings.DataSettings.test]
			id = self.list_applis[count].id
			if (self.list_applis[count].Title in self.list_Truths):
				title = self.list_applis[count].Title
			elif (self.list_applis[count].id in self.translation):
				title = self.translation[self.list_applis[count].id]
			if(title in self.list_Truths):
				exist=True
			else:
				exist=False
			if (exist):
				res = self.list_Truths[title]
				comp = self.list_applis[count].getComparision(res)

				tested.append(comp[settings.DataSettings.test][0])
				tested.append(comp[settings.DataSettings.test][1])
				tested.append(comp[settings.DataSettings.test][2])
				tested.append(comp[settings.DataSettings.test][3])
				tested.append(comp[settings.DataSettings.test][4])
				tested.append(comp[settings.DataSettings.test][5])
				tested.append(comp[settings.DataSettings.test][6])
				tested.append(comp[settings.DataSettings.test][7])

				test[0].append([curr[0], self.colors[3]])
				test[1].append([curr[1], self.colors[tested[0]]])
				test[2].append([curr[2], self.colors[tested[1]]])
				test[3].append([curr[3], self.colors[tested[2]]])
				test[4].append([curr[4], self.colors[tested[3]]])
				test[5].append([curr[5], self.colors[tested[4]]])
				test[6].append([curr[6], self.colors[tested[5]]])
				test[7].append([curr[7], self.colors[tested[6]]])
				test[8].append([curr[8], self.colors[tested[7]]])

			else:
				test[0].append([curr[0], self.colors[3]])
				test[1].append([curr[1], self.colors[3]])
				test[2].append([curr[2], self.colors[3]])
				test[3].append([curr[3], self.colors[3]])
				test[4].append([curr[4], self.colors[3]])
				test[5].append([curr[5], self.colors[3]])
				test[6].append([curr[6], self.colors[3]])
				test[7].append([curr[7], self.colors[3]])
				test[8].append([curr[8], self.colors[3]])

		return test

	def getTest2(self):
		"""
		return the test2 data of the applications, include the comparison data
		:return:the data
		"""
		test = [[], [], [], [],[],[],[],[],[]]
		for count in range(0, len(self.list_applis)):
			tested = []
			exist = False
			title=""
			curr = self.list_applis[count].getData()[settings.DataSettings.test2]
			if (self.list_applis[count].Title in self.list_Truths):
				title = self.list_applis[count].Title
			elif (self.list_applis[count].id in self.translation):
				title = self.translation[self.list_applis[count].id]
			if(title in self.list_Truths):
				exist=True
			else:
				exist=False
			if (exist):
				res = self.list_Truths[title]
				comp = self.list_applis[count].getComparision(res)

				tested.append(comp[settings.DataSettings.test2][0])
				tested.append(comp[settings.DataSettings.test2][1])
				tested.append(comp[settings.DataSettings.test2][2])
				tested.append(comp[settings.DataSettings.test2][3])
				tested.append(comp[settings.DataSettings.test2][4])
				tested.append(comp[settings.DataSettings.test2][5])
				tested.append(comp[settings.DataSettings.test2][6])
				tested.append(comp[settings.DataSettings.test2][7])

				test[0].append([curr[0], self.colors[3]])
				test[1].append([curr[1], self.colors[tested[0]]])
				test[2].append([curr[2], self.colors[tested[1]]])
				test[3].append([curr[3], self.colors[tested[2]]])
				test[4].append([curr[4], self.colors[tested[3]]])
				test[5].append([curr[5], self.colors[tested[4]]])
				test[6].append([curr[6], self.colors[tested[5]]])
				test[7].append([curr[7], self.colors[tested[6]]])
				test[8].append([curr[8], self.colors[tested[7]]])

			else:
				test[0].append([curr[0], self.colors[3]])
				test[1].append([curr[1], self.colors[3]])
				test[2].append([curr[2], self.colors[3]])
				test[3].append([curr[3], self.colors[3]])
				test[4].append([curr[4], self.colors[3]])
				test[5].append([curr[5], self.colors[3]])
				test[6].append([curr[6], self.colors[3]])
				test[7].append([curr[7], self.colors[3]])
				test[8].append([curr[8], self.colors[3]])

		return test

	def getTest3(self):
		"""
		return the test3 data of the applications, include the comparison data
		:return:the data
		"""
		test = [[], [], [], [],[],[],[],[],[]]
		for count in range(0, len(self.list_applis)):
			tested = []
			exist = False
			title=""
			curr = self.list_applis[count].getData()[settings.DataSettings.test3]
			id=self.list_applis[count].id
			if (self.list_applis[count].Title in self.list_Truths):
				title = self.list_applis[count].Title
			elif (self.list_applis[count].id in self.translation):
				title = self.translation[self.list_applis[count].id]
			if(title in self.list_Truths):
				exist=True
			else:
				exist=False
			if (exist):
				res = self.list_Truths[title]
				comp = self.list_applis[count].getComparision(res)

				tested.append(comp[settings.DataSettings.test3][0])
				tested.append(comp[settings.DataSettings.test3][1])
				tested.append(comp[settings.DataSettings.test3][2])
				tested.append(comp[settings.DataSettings.test3][3])
				tested.append(comp[settings.DataSettings.test3][4])
				tested.append(comp[settings.DataSettings.test3][5])
				tested.append(comp[settings.DataSettings.test3][6])
				tested.append(comp[settings.DataSettings.test3][7])

				test[0].append([id,self.colors[3]])
				test[1].append([curr[1], self.colors[tested[0]]])
				test[2].append([curr[2], self.colors[tested[1]]])
				test[3].append([curr[3], self.colors[tested[2]]])
				test[4].append([curr[4], self.colors[tested[3]]])
				test[5].append([curr[5], self.colors[tested[4]]])
				test[6].append([curr[6], self.colors[tested[5]]])
				test[7].append([curr[7], self.colors[tested[6]]])
				test[8].append([curr[8], self.colors[tested[7]]])

			else:
				test[0].append([curr[0], self.colors[3]])
				test[1].append([curr[1], self.colors[3]])
				test[2].append([curr[2], self.colors[3]])
				test[3].append([curr[3], self.colors[3]])
				test[4].append([curr[4], self.colors[3]])
				test[5].append([curr[5], self.colors[3]])
				test[6].append([curr[6], self.colors[3]])
				test[7].append([curr[7], self.colors[3]])
				test[8].append([curr[8], self.colors[3]])

		return test

	def getAds_Test(self):
		tempo=application.application() #empty app, for amount of stuff in categories
		ads=[]
		for a in range(0,len(tempo.getData()[settings.DataSettings.ads])):
			ads.append([])

		for count in range(0,len(self.list_applis)):
			tested=[]
			exist=False
			title=""
			curr=self.list_applis[count].getData()[settings.DataSettings.ads]
			if(self.list_applis[count].Title in self.list_Truths):
				title=self.list_applis[count].Title
			elif(self.list_applis[count].id in self.translation):
				title=self.translation[self.list_applis[count].id]
			if(title in self.list_Truths):
				exist=True
			else:
				exist=False
			if(exist):
				res=self.list_Truths[title]
				comp=self.list_applis[count].getComparision(res)
				for a in range(0,len(comp[settings.DataSettings.ads])):
					tested.append(comp[settings.DataSettings.ads][a])
				print(len(curr))
				for a in range(1,len(curr)):
					ads[0].append([curr[0], self.colors[3]])
					ads[a].append([curr[a], self.colors[tested[a-1]]])
			else:
				for a in range(1,len(curr)-1):
					ads[a].append([curr[a], self.colors[3]])
		return ads

	def getAds(self):
		"""
		return the advertisement data of the applications, include the comparison data
		:return:the data
		"""
		ads = [[], [], [], [],[]]
		for count in range(0, len(self.list_applis)):
			tested=[]
			exist=False
			title=""
			curr=self.list_applis[count].getData()[settings.DataSettings.ads]
			if(self.list_applis[count].Title in self.list_Truths):
				title=self.list_applis[count].Title
			#	exist=True
			elif(self.list_applis[count].id in self.translation):
				title=self.translation[self.list_applis[count].id]
			#	exist=True
			if(title in self.list_Truths):
				exist=True
			else:
				exist=False
			if(exist):
				res = self.list_Truths[title]
				comp=self.list_applis[count].getComparision(res)
				tested.append(comp[settings.DataSettings.ads][0])
				tested.append(comp[settings.DataSettings.ads][1])
				tested.append(comp[settings.DataSettings.ads][2])
				tested.append(comp[settings.DataSettings.ads][3])
				ads[0].append([curr[0],self.colors[3]])
				ads[1].append([curr[1], self.colors[tested[0]]])
				ads[2].append([curr[2], self.colors[tested[1]]])
				ads[3].append([curr[3], self.colors[tested[2]]])
				ads[4].append([curr[4], self.colors[tested[3]]])

			else:
				ads[0].append([curr[0],self.colors[3]])
				ads[1].append([curr[1],self.colors[3]])
				ads[2].append([curr[2],self.colors[3]])
				ads[3].append([curr[3],self.colors[3]])
				ads[4].append([curr[4],self.colors[3]])
		return ads

	def getStructure(self):
		"""
		return the structure data of the applications, include the comparison data
		:return:the data
		"""
		structure=[[],[]]
		for count in range(0,len(self.list_applis)):
			tested=[]
			exist=False
			title=""
			curr=self.list_applis[count].getData()[settings.DataSettings.structure]
			if(self.list_applis[count].Title in self.list_Truths):
				title=self.list_applis[count].Title
			elif(self.list_applis[count].id in self.translation):
				title=self.translation[self.list_applis[count].id]

			if(title in self.list_Truths):
				exist=True
			else:
				exist=False
			if(exist):
				res=self.list_Truths[title]
				comp=self.list_applis[count].getComparision(res)
				tested.append(comp[settings.DataSettings.structure][0])
				structure[0].append([curr[0],self.colors[3]])
				structure[1].append([curr[1],self.colors[tested[0]]])
			else:
				structure[0].append([curr[0], self.colors[3]])
				structure[1].append([curr[1], self.colors[3]])
		return structure



	def analyse_single(self,folder, linux):

		"""
		analyse a single application
		:param folder: folder containing the source code and the resources of the application
		:param linux: boolean indicating if it's called from a linux machine or a windows machine
			file path format is different
		:return: application object with the predicted values
		"""
		global jadx #was this decompiled with jadx
		global file_count #total number of files in the datasets(used to give progress)
		global file_done #total number of files already analyzed

		result = application.application()
		result.name = folder
		notification_perm=False
		SaveInFile=False #should the results be saved in a file?
			#save, if aspect is detected, the pathfile, the name of the application and the line that raised the flag

		if SaveInFile==True:
			#TODO: make name generic
			fileRew=open(settings.AnalysisInspectionFileNames.RewardedAd, "a+", encoding="utf-8")
			fileCon = open(settings.AnalysisInspectionFileNames.ConsummableMicrotransaction, "a+", encoding="utf-8")
			filePerm=open(settings.AnalysisInspectionFileNames.PermanentMicrotransaction, "a+", encoding="utf-8")
			fileInterOne=open(settings.AnalysisInspectionFileNames.IntersitialAds, "a+", encoding="utf-8")
			fileInterTwo=open(settings.AnalysisInspectionFileNames.InterstitialAdsTwo, "a+", encoding="utf-8")
			fileIAP = open(settings.AnalysisInspectionFileNames.InAppPurchase, "a+", encoding="utf-8")
			fileLeader=open(settings.AnalysisInspectionFileNames.Leaderboard, "a+", encoding="utf-8")
			fileRemoveAds=open(settings.AnalysisInspectionFileNames.RemoveAds, "a+", encoding="utf-8")

			fileTestOne=open(settings.AnalysisInspectionFileNames.fileTestOne, "a+", encoding="utf-8")
			fileTestTwo=open(settings.AnalysisInspectionFileNames.fileTestTwo, "a+", encoding="utf-8")
			fileTestThree=open(settings.AnalysisInspectionFileNames.fileTestThree, "a+", encoding="utf-8")
			fileTestFour=open(settings.AnalysisInspectionFileNames.fileTestFour, "a+", encoding="utf-8")
			fileTestFive=open(settings.AnalysisInspectionFileNames.fileTestFive, "a+", encoding="utf-8")
			fileTestSix=open(settings.AnalysisInspectionFileNames.fileTestSix, "a+", encoding="utf-8")
			fileTestSeven=open(settings.AnalysisInspectionFileNames.fileTestSeven, "a+", encoding="utf-8")
			fileTestEight=open(settings.AnalysisInspectionFileNames.fileTestEight, "a+", encoding="utf-8")
			fileTestOneBad = open(settings.AnalysisInspectionFileNames.fileTestOneBad, "a+", encoding="utf-8")
			fileTestTwoBad  = open(settings.AnalysisInspectionFileNames.fileTestTwoBad, "a+", encoding="utf-8")
			fileTestThreeBad  = open(settings.AnalysisInspectionFileNames.fileTestThreeBad, "a+", encoding="utf-8")
			fileTestFourBad  = open(settings.AnalysisInspectionFileNames.fileTestFourBad, "a+", encoding="utf-8")
			fileTestFiveBad  = open(settings.AnalysisInspectionFileNames.fileTestFiveBad, "a+", encoding="utf-8")
			fileTestSixBad  = open(settings.AnalysisInspectionFileNames.fileTestSixBad, "a+", encoding="utf-8")
			fileTestSevenBad  = open(settings.AnalysisInspectionFileNames.fileTestSevenBad, "a+", encoding="utf-8")
			fileTestEightBad  = open(settings.AnalysisInspectionFileNames.fileTestEightBad, "a+", encoding="utf-8")

			fileTestOneb =open(settings.AnalysisInspectionFileNames.fileTestOneb, "a+", encoding="utf-8")
			fileTestTwob =open(settings.AnalysisInspectionFileNames.fileTestTwob, "a+", encoding="utf-8")
			fileTestThreeb =open(settings.AnalysisInspectionFileNames.fileTestThreeb, "a+", encoding="utf-8")
			fileTestFourb =open(settings.AnalysisInspectionFileNames.fileTestFourb, "a+", encoding="utf-8")
			fileTestFiveb =open(settings.AnalysisInspectionFileNames.fileTestFiveb, "a+", encoding="utf-8")
			fileTestSixb =open(settings.AnalysisInspectionFileNames.fileTestSixb, "a+", encoding="utf-8")
			fileTestSevenb =open(settings.AnalysisInspectionFileNames.fileTestSevenb, "a+", encoding="utf-8")
			fileTestEightb =open(settings.AnalysisInspectionFileNames.fileTestEightb, "a+", encoding="utf-8")
			fileTestOnebBad =open(settings.AnalysisInspectionFileNames.fileTestOnebBad, "a+", encoding="utf-8")
			fileTestTwobBad =open(settings.AnalysisInspectionFileNames.fileTestTwobBad, "a+", encoding="utf-8")
			fileTestThreebBad =open(settings.AnalysisInspectionFileNames.fileTestThreebBad, "a+", encoding="utf-8")
			fileTestFourbBad =open(settings.AnalysisInspectionFileNames.fileTestFourbBad, "a+", encoding="utf-8")
			fileTestFivebBad =open(settings.AnalysisInspectionFileNames.fileTestFivebBad, "a+", encoding="utf-8")
			fileTestSixbBad =open(settings.AnalysisInspectionFileNames.fileTestSixbBad, "a+", encoding="utf-8")
			fileTestSevenbBad =open(settings.AnalysisInspectionFileNames.fileTestSevenbBad, "a+", encoding="utf-8")
			fileTestEightbBad =open(settings.AnalysisInspectionFileNames.fileTestEightbBad, "a+", encoding="utf-8")

			fileTestOnec =open(settings.AnalysisInspectionFileNames.fileTestOnec, "a+", encoding="utf-8")
			fileTestTwoc =open(settings.AnalysisInspectionFileNames.fileTestTwoc, "a+", encoding="utf-8")
			fileTestThreec =open(settings.AnalysisInspectionFileNames.fileTestThreec, "a+", encoding="utf-8")
			fileTestFourc =open(settings.AnalysisInspectionFileNames.fileTestFourbc, "a+", encoding="utf-8")
			fileTestFivec =open(settings.AnalysisInspectionFileNames.fileTestFivec, "a+", encoding="utf-8")
			fileTestSixc =open(settings.AnalysisInspectionFileNames.fileTestSixc, "a+", encoding="utf-8")
			fileTestSevenc =open(settings.AnalysisInspectionFileNames.fileTestSevenc, "a+", encoding="utf-8")
			fileTestEightc =open(settings.AnalysisInspectionFileNames.fileTestEightc, "a+", encoding="utf-8")
			fileTestOnecBad =open(settings.AnalysisInspectionFileNames.fileTestOnecBad, "a+", encoding="utf-8")
			fileTestTwocBad =open(settings.AnalysisInspectionFileNames.fileTestTwocBad, "a+", encoding="utf-8")
			fileTestThreecBad =open(settings.AnalysisInspectionFileNames.fileTestThreecBad, "a+", encoding="utf-8")
			fileTestFourcBad =open(settings.AnalysisInspectionFileNames.fileTestFourcBad, "a+", encoding="utf-8")
			fileTestFivecBad =open(settings.AnalysisInspectionFileNames.fileTestFivecBad, "a+", encoding="utf-8")
			fileTestSixcBad =open(settings.AnalysisInspectionFileNames.fileTestSixcBad, "a+", encoding="utf-8")
			fileTestSevencBad =open(settings.AnalysisInspectionFileNames.fileTestSevencBad, "a+", encoding="utf-8")
			fileTestEightcBad =open(settings.AnalysisInspectionFileNames.fileTestEightcBad, "a+", encoding="utf-8")

		if(jadx): #set the relevant file paths for apps decompiled with Jadx
			if (linux):
				manExtension = settings.JadxLocationInfo.Linux.manifest
				decExtension = settings.JadxLocationInfo.Linux.sourceCode
				unpackExtension = settings.JadxLocationInfo.Linux.Resources
			else: #If ran from Windows
				manExtension = settings.JadxLocationInfo.Windows.manifest
				decExtension = settings.JadxLocationInfo.Windows.sourceCode
				unpackExtension = settings.JadxLocationInfo.Windows.Resources
		else:
			if(linux):
				manExtension= settings.DexLocationInfo.Linux.manifest
				decExtension=settings.DexLocationInfo.Linux.decExtension
				unpackExtension=settings.DexLocationInfo.Linux.unpackExtension
			else:
				manExtension=settings.DexLocationInfo.Windows.manifest
				decExtension = settings.DexLocationInfo.Windows.decExtension
				unpackExtension = settings.DexLocationInfo.Windows.unpackExtension

		# get app ID
		if(os.path.exists((folder+manExtension))):
			manifest = open(folder + manExtension,encoding='utf8')
			man=manifest.read()
			position_first = man.find("package=\"") + 9
			position_last = man.find("\"", position_first)
			result.id = man[position_first:position_last]
			manifest.close()
			if(len(result.id)>1):
				GetStoreInfo(result)
		else:
			print(result.id,"ID couldn't be retrieved")

		if(os.path.exists(folder+manExtension)):
			with open(folder+manExtension,encoding="cp437") as manFile:
				man = manFile.read()
				if ( settings.AnalysisPatterns.NotificationPermission in man):
					result.push_notification = True
					result.NotifPerm=True
			manifest.close()

		other = Model.getOtherApp(self, result)
		filing=False
		if other is not None:
			#what is being tested in each group
			checkTest1 = (other.push_notification)
			checkTest2=(other.interstitialAds)
			checkTest3=(other.subIAP)
		else:
			filing=False

		for (root, dirs, files) in os.walk((folder + decExtension), topdown=True):
			for filer in files:
				if(linux): #linux environment
					checking = root + "/" + filer
					checking2=checking.lower()
				else:
					checking = root + "\\" + filer
				if(filer.endswith(settings.AnalysisSettings.FileExtension) and (not checking2 in settings.AnalysisSettings.mainExclusion)):
					file_one = open(checking, encoding="cp437")

					if(settings.AnalysisSettings.LineByLine):
						line=file_one.readlines()
					else:
						line = file_one.read()
					#TODO: check this

					if (not result.test1) or SaveInFile:
						if test_one.search(line):
							result.test1 = True
							if (filing == True):
								if (checkTest1==True):
									fileTestOne.write(result.Title + " in " + checking + "\n")
								else:
									fileTestOneBad.write(result.Title + " in " + checking + "\n")

					if (not result.test2) or SaveInFile:
						if test_two.search(line):
							result.test2 = True
							if (filing == True):
								if (checkTest1==True):
									fileTestTwo.write(result.Title + " in " + checking + "\n")
								else:
									fileTestTwoBad.write(result.Title + " in " + checking + "\n")

					if (not result.test3) or SaveInFile:
						if test_three.search(line):
							result.test3 = True
							if (filing == True):
								if (checkTest1==True):
									fileTestThree.write(result.Title + " in " + checking + "\n")
								else:
									fileTestThreeBad.write(result.Title + " in " + checking + "\n")

					if (not result.test4) or SaveInFile:
						if test_four.search(line):
							result.test4 = True
							if (filing == True):
								if (checkTest1==True):
									fileTestFour.write(result.Title + " in " + checking + "\n")
								else:
									fileTestFourBad.write(result.Title + " in " + checking + "\n")

					if (not result.test5) or SaveInFile:
						if test_five.search(line):
							result.test5 = True
							if (filing == True):
								if (checkTest1==True):
									fileTestFive.write(result.Title + " in " + checking + "\n")
								else:
									fileTestFiveBad.write(result.Title + " in " + checking + "\n")

					if (not result.test6) or SaveInFile:
						if test_six.search(line):
							result.test6 = True
							if (filing == True):
								if (checkTest1==True):
									fileTestSix.write(result.Title + " in " + checking + "\n")
								else:
									fileTestSixBad.write(result.Title + " in " + checking + "\n")

					if (not result.test7) or SaveInFile:
						if test_seven.search(line):
							result.test7 = True
							if (filing == True):
								if (checkTest1==True):
									fileTestSeven.write(result.Title + " in " + checking + "\n")
								else:
									fileTestSevenBad.write(result.Title + " in " + checking + "\n")

					if (not result.test8) or SaveInFile:
						if test_eight.search(line):
							result.test8 = True
							if (filing == True):
								if (checkTest1==True):
									fileTestEight.write(result.Title + " in " + checking + "\n")
								else:
									fileTestEightBad.write(result.Title + " in " + checking + "\n")

					if (not result.test9) or SaveInFile:
						if test_nine.search(line):
							result.test9 = True
							if (filing == True):
								if(checkTest2==True):
									fileTestOneb.write(result.Title + " in " + checking + "\n")
								else:
									fileTestOnebBad.write(result.Title + " in " + checking + "\n")

					if (not result.test10) or SaveInFile:
						if test_ten.search(line):
							result.test10 = True
							if (filing == True):
								#if (other.push_notification == True):
								if (checkTest2 == True):
									fileTestTwob.write(result.Title + " in " + checking + "\n")
								else:
									fileTestTwobBad.write(result.Title + " in " + checking + "\n")

					if (not result.test11) or SaveInFile:
						if test_eleven.search(line):
							result.test11 = True
							if (filing == True):
								if (checkTest2 == True):
									fileTestThreeb.write(result.Title + " in " + checking + "\n")
								else:
									fileTestThreebBad.write(result.Title + " in " + checking + "\n")

					if (not result.test12) or SaveInFile:
						if test_twelve.search(line):
							result.test12 = True
							if (filing == True):
								if (checkTest2 == True):
									fileTestFourb.write(result.Title + " in " + checking + "\n")
								else:
									fileTestFourbBad.write(result.Title + " in " + checking + "\n")

					if (not result.test13) or SaveInFile:
						if test_thirteen.search(line):
							result.test13 = True
							if (filing == True):
								if (checkTest2 == True):
									fileTestFiveb.write(result.Title + " in " + checking + "\n")
								else:
									fileTestFivebBad.write(result.Title + " in " + checking + "\n")

					if (not result.test14) or SaveInFile:
						if test_fourteen.search(line):
							result.test14 = True
							if (filing == True):
								if (checkTest2 == True):
									fileTestSixb.write(result.Title + " in " + checking + "\n")
								else:
									fileTestSixbBad.write(result.Title + " in " + checking + "\n")

					if (not result.test15) or SaveInFile:
						if test_fifteen.search(line):
							result.test15 = True
							if (filing == True):
								if (checkTest2 == True):
									fileTestSevenb.write(result.Title + " in " + checking + "\n")
								else:
									fileTestSevenbBad.write(result.Title + " in " + checking + "\n")

					if (not result.test16) or SaveInFile:
						if test_sixteen.search(line):
							result.test16 = True
							if (filing == True):
								if (checkTest2 == True):
									fileTestEightb.write(result.Title + " in " + checking + "\n")
								else:
									fileTestEightbBad.write(result.Title + " in " + checking + "\n")
								fileTestEightb.write(result.Title + "=test7=" + line + " in " + checking + "\n")

					if (not result.test17) or SaveInFile:
						if test_seventeen.search(line):
							result.push_notification = True
							if (filing == True):
								if (checkTest3 == True):
									fileTestOnec.write(result.Title + " in " + checking + "\n")
								else:
									fileTestOnecBad.write(result.Title + " in " + checking + "\n")

					if (not result.test18) or SaveInFile:
						if test_eigteen.search(line):
							result.push_notification = True
							if (filing == True):
								if (checkTest3 == True):
									fileTestTwoc.write(result.Title + " in " + checking + "\n")
								else:
									fileTestTwocBad.write(result.Title + " in " + checking + "\n")

					if (not result.test19) or SaveInFile:
						if test_nineteen.search(line):
							result.push_notification = True
							if (filing == True):
								if (checkTest3 == True):
									fileTestThreec.write(result.Title + " in " + checking + "\n")
								else:
									fileTestThreecBad.write(result.Title + " in " + checking + "\n")

					if (not result.test20) or SaveInFile:
						if test_twenty.search(line):
							result.test20 = True
							if (filing == True):
								if (checkTest2 == True):
									fileTestFourc.write(result.Title + " in " + checking + "\n")
								else:
									fileTestFourcBad.write(result.Title + " in " + checking + "\n")

					if (not result.test21) or SaveInFile:
						if test_twentyone.search(line):
							result.test21 = True
							if (filing == True):
								if (checkTest2 == True):
									fileTestFivec.write(result.Title + " in " + checking + "\n")
								else:
									fileTestFivecBad.write(result.Title + " in " + checking + "\n")

					if (not result.test22) or SaveInFile:
						if test_twentytwo.search(line):
							result.test22 = True
							if (filing == True):
								if (checkTest3 == True):
									fileTestSixc.write(result.Title + " in " + checking + "\n")
								else:
									fileTestSixcBad.write(result.Title + " in " + checking + "\n")

					if (not result.test23) or SaveInFile:
						if test_twentrythree.search(line):
							result.test23 = True
							if(filing==True):
								if (checkTest3 == True):
									fileTestSevenc.write(result.Title + " in " + checking + "\n")
								else:
									fileTestSevencBad.write(result.Title + " in " + checking + "\n")

					if (not result.test24) or SaveInFile:
						if test_twentyfour.search(line):
							result.test24 = True
							if (filing == True):
								if (checkTest3 == True):
									fileTestEightc.write(result.Title + " in " + checking + "\n")
								else:
									fileTestEightcBad.write(result.Title + " in " + checking + "\n")

					file_one.close()

				file_done = file_done + 1

				global threshold
				curr=(file_done/file_count)*100
				if(curr>threshold):
					print(str(threshold)+"%")
					threshold=threshold+1

		if SaveInFile==True:
			fileRew.close()
			fileCon.close()
			filePerm.close()
			fileInterOne.close()
			fileInterTwo.close()
			fileIAP.close()

			fileTestOne.write("\n")
			fileTestTwo.write("\n")
			fileTestThree.write("\n")
			fileTestFour.write("\n")
			fileTestFive.write("\n")
			fileTestSix.write("\n")
			fileTestSeven.write("\n")
			fileTestEight.write("\n")

			fileTestOne.close()
			fileTestTwo.close()
			fileTestThree.close()
			fileTestFour.close()
			fileTestFive.close()
			fileTestSix.close()
			fileTestSeven.close()
			fileTestEight.close()
			fileTestOneBad.close()
			fileTestTwoBad.close()
			fileTestThreeBad.close()
			fileTestFourBad.close()
			fileTestFiveBad.close()
			fileTestSixBad.close()
			fileTestSevenBad.close()
			fileTestEightBad.close()

			fileTestOneb.write("\n")
			fileTestTwob.write("\n")
			fileTestThreeb.write("\n")
			fileTestFourb.write("\n")
			fileTestFiveb.write("\n")
			fileTestSixb.write("\n")
			fileTestSevenb.write("\n")
			fileTestEightb.write("\n")

			fileTestOneb.close()
			fileTestTwob.close()
			fileTestThreeb.close()
			fileTestFourb.close()
			fileTestFiveb.close()
			fileTestSixb.close()
			fileTestSevenb.close()
			fileTestEightb.close()
			fileTestOnebBad.close()
			fileTestTwobBad.close()
			fileTestThreebBad.close()
			fileTestFourbBad.close()
			fileTestFivebBad.close()
			fileTestSixbBad.close()
			fileTestSevenbBad.close()
			fileTestEightbBad.close()

			fileTestOnec.write("\n")
			fileTestTwoc.write("\n")
			fileTestThreec.write("\n")
			fileTestFourc.write("\n")
			fileTestFivec.write("\n")
			fileTestSixc.write("\n")
			fileTestSevenc.write("\n")
			fileTestEightc.write("\n")

			fileTestOnec.close()
			fileTestTwoc.close()
			fileTestThreec.close()
			fileTestFourc.close()
			fileTestFivec.close()
			fileTestSixc.close()
			fileTestSevenc.close()
			fileTestEightc.close()
			fileTestOnecBad.close()
			fileTestTwocBad.close()
			fileTestThreecBad.close()
			fileTestFourcBad.close()
			fileTestFivecBad.close()
			fileTestSixcBad.close()
			fileTestSevencBad.close()
			fileTestEightcBad.close()

		return result

	#deprecated, use analyse_allT instead
	def analyse_all(self,folder):
		"""
		analyse all apps in the folder
		:param folder: folder containing the applications code folder
		:return: nothing
		"""
		for appsDir in os.listdir(folder):
			path=folder+appsDir
			appli= Model.analyse_single(path, 0)
			self.list_applis.append(appli)

	def analyse_allT(self, folder, linux):
		"""
		analyse all apps in the folder
		:param folder: folder containing the applications code folder
		:return: nothing
		"""
		tasks=[]
		global jadx
		if(linux):
			if(jadx):
				decExtension = settings.JadxLocationInfo.Linux.sourceCode
				unpackExtension=settings.JadxLocationInfo.Linux.Resources
			else:
				decExtension = settings.DexLocationInfo.Linux.sourceCode
				unpackExtension = settings.DexLocationInfo.Linux.Resources
		else:
			if(jadx):
				decExtension = settings.JadxLocationInfo.Windows.sourceCode
				unpackExtension = settings.JadxLocationInfo.Windows.Resources
			else:
				decExtension = settings.DexLocationInfo.Windows.sourceCode
				unpackExtension = settings.DexLocationInfo.Windows.Resources

		global file_count
		for dirs in os.listdir(folder):
			#TODO: better names
			for (root, dir, files) in os.walk((folder + dirs + decExtension), topdown=True):
				file_count = file_count + len(files)
		print("counting done",file_count)

		ts=time.time()
		with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
			for appFolder in os.listdir(folder):
				path=folder+appFolder
				tasks.append(executor.submit(Model.analyse_single, self,path,linux))
			for future in as_completed(tasks):
				self.list_applis.append(future.result())

		ts_end=time.time()
		time_total=ts_end-ts
		print("time start:",ts)
		print("time done:",ts_end)
		print("time taken to look at it all:",time_total)
		self.list_applis.sort(key=lambda x:x.Title)


	def separate(self,a):
		"""
		separate the apps containing an aspect from the apps not containing the same aspect
		results are written in the "separated" folder
		:return: nothing
		"""
		Dataset = Truths_final.Truth_final()
		Dataset.loadTruth_final(settings.Separation.Dataset)

		AppsInfo = Dataset.getTruths_final()
		a=0
		AppIDs=open(settings.Separation.DecompiledAppsID,"r")
		applicationsCheck=AppIDs.readlines()

		strippedIDs=[]
		for ID in applicationsCheck:
			strippedIDs.append(ID.strip())

		main=settings.Separation.OutputFolder
		included = open((main+settings.Separation.includeFileName), "w", encoding="utf-8")
		excluded = open((main+settings.Separation.excludeFileName), "w", encoding="utf-8")
		for dirs in AppsInfo:
			app=AppsInfo[dirs]
			if(dirs in self.translation_name_to_id):
				app.id=self.translation_name_to_id[dirs]
			if(app.id in strippedIDs):
				if (app.subIAP):
					included.write(app.id + "\n")
				else:
					excluded.write(app.id + "\n")
				a=a+1
		included.close()
		excluded.close()
		print("number treated=",a)