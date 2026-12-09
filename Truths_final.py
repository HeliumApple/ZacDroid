import pandas as pd #53 21 43 85
import application

import re

from settings import DatabaseSettings as Data

def detective(content,comparators):
	content_low=content.lower()
	for a in comparators:
		a=a.lower()
		if a=="abonnement": #TODO: what's this?
			if a in content_low:
				return True

		if a in content_low:
			return True
	return False


class Truth_final:
	list_apps={}
	tempoAll=[]

	def checkConsummable(self,data,count):
		check = data[Data.MicrotransactionName][count]#microtransaction
		if (isinstance(check, str)):
			return detective(check,Data.ConsummableMicrotransactionChecks)
		else:
			return False

	def getYearPub(self,data,count):
		check=data[Data.YearPubName][count]
		return check.strip()

	def checkPermanent(self,data,count):
		check = data[Data.MicrotransactionName][count]
		if (isinstance(check, str)):
			checker = re.split(', | \n |,',check)
			return detective(check,Data.PermanentMicrotransactionChecks)
		else:
			return False

	def checkSub(self,data,count):
		check=data[Data.MicrotransactionName][count]
		if (isinstance(check, str)):
			return detective(check,Data.SubMicrotransactionChecks)
		else:
			return False


	def checkRewarded(self,data,count):
		check=data[Data.AdName][count]
		if(isinstance(check,str)):
			checker = re.split(', | \n |,',check)
			return detective(check,Data.RewardedAdChecks)
		else:
			return False

	def checkInterstitial(self,data,count):
		check=data[Data.AdName][count]
		if (isinstance(check, str)):
			checker = re.split(', | \n |,',check)
			return detective(check, Data.InterstitialAdChecks)
		else:
			return False

	def checkNative(self,data,count):
		check = data[Data.AdName][count]
		if (isinstance(check, str)):
			checker = re.split(', | \n |,', check)
			return detective(check, Data.NativeAdsChecks)
		else:
			return False

	def checkOfferwall(self,data,count):
		check = data[Data.AdName][count]
		if (isinstance(check, str)):
			checker = re.split(', | \n |,', check)
			return detective(check, Data.OfferwallChecks)
		else:
			return False

	def checkInteractiveAd(self,data,count):
		check = data[Data.AdName][count]
		if (isinstance(check, str)):
			checker = re.split(', | \n |,', check)
			return detective(check, Data.InteractiveAdChecks)
		else:
			return False

	def checkNotification(self,data,count):
		check = data[Data.MechanicName][count]
		if (isinstance(check, str)):
			checker = re.split(', | \n |,', check)
			return detective(check, Data.notificationChecks)
		else:
			return False

	def checkNotifPerm(self,data,count):
		check = data[Data.notificationPermissionName][count]
		if (isinstance(check, str)):
			checker = re.split(', | \n |,', check)
			return detective(check, Data.notificationPermissionChecks)
		else:
			return False


	def checkLeaderboard(self,data,count):
		check = data[Data.SocialMechanicsName][count]
		#TODO:find what is the real error return
		if(isinstance(check,str)):
			checker = re.split(', | \n |,', check)
			return detective(check, Data.leaderboardChecks)
		else:
			return False

	def checkDeveloper(self,data,count):
		check=data[Data.devName][count]
		return check

	def checkRemoveAds(self,data,count):
		check = data[Data.MicrotransactionName][count]
		# TODO:find what is the real error return
		if (isinstance(check, str)):
			checker = re.split(', | \n |,', check)
			return detective(check, Data.removeAds)
		else:
			return False

	def get_indicated_id(self,data,count):
		tempo_more = data[Data.idName][count]
		is_nan_more = (isinstance(tempo_more, str))
		if is_nan_more:
			url = data[Data.idName][count].strip()
			pos = url.find("id")
			url = url[(pos + 3):]
			end = url.find("&")
			if (not end == -1):
				url = url[:end]
				return url
			else:
				return ""
		else:
			return ""

	def time_converter(self,date):
		if(len(date)>10):
			tempo=date.split(' ')
			days=tempo[0]
			time=tempo[1]

			tempo2=days.split('-')
			month=tempo2[0]
			day=tempo2[1]
			year=tempo2[2]

			if(month<10):
				month="0"+month
			if(day<10):
				day="0"+day

			newDate=year+"-"+month+"-"+day
			return newDate
		else:
			return 'zzzzzz'


#TODO: make names generic
	def loadTruth_final(self,file):
		print(file,"final")
		#TODO:remove hard-coded value
		data = pd.read_excel(io=file, sheet_name=Data.dataSheet)
		secondata=pd.read_excel(io=file,sheet_name=Data.secondSheet)
		seconddf=pd.DataFrame(secondata)
		df=pd.DataFrame(data)
		for count in range(len(df[Data.TitleName])): #Titre de jeu (Android)
			#try:
			app=application.application()
			tempo = df[Data.TitleName][count]
			tempo2 = df[Data.adPresence][count]
			tempo3 = df[Data.status][count]
			is_nan = (isinstance(tempo, str) and (isinstance(tempo2, str) or isinstance(tempo2, bool) or True) and isinstance(tempo3, str))
			if is_nan:
				if tempo3.lower()==Data.statusFree:
					app.gratuite=True
				if tempo3.lower()==Data.statusPaid:
					app.gratuite=True
			tempo_more = df[Data.TitleName][count]
			is_nan_more = (isinstance(tempo_more, str))
			if is_nan and app.gratuite:
				app.name=df[Data.TitleName][count].strip()
				app.publicationYear=df[Data.YearPubName][count]#année publication
				app.publicationYear=count
				app.version=df[Data.VersionName][count]#version testé

				app.consummableIAP = self.checkConsummable(df, count)
				app.permanentIAP = self.checkPermanent(df,count)
				app.subIAP = self.checkSub(df,count)
				app.offerwall=self.checkOfferwall(df,count)

				app.rewardedAds=self.checkRewarded(df,count)
				app.interstitialAds=self.checkInterstitial(df,count)
				app.interactiveAds=self.checkInteractiveAd(df,count)
				app.nativeAds=self.checkNative(df,count)

				app.push_notification=self.checkNotification(df,count)

				app.leaderboard=self.checkLeaderboard(df,count)
				app.shownDeveloper=self.checkDeveloper(df,count)
				app.removeAds=self.checkRemoveAds(df,count)

				app.indicated_id=self.get_indicated_id(df,count)

				#if is_nan_more:
				#	app.url=df["Q2.3.1"][count].strip()
				# if(app.name in self.list_apps):
				# 	print("what?")
				# 	#print(app.name)
				# 	if(app.dateTest>self.list_apps[app.name].dateTest):
				#
				# 		print(app.dateTest,"is better than",self.list_apps[app.name].dateTest)
				# 		self.list_apps[app.name].recent=False
				# 		app.recent=True
				# 		self.list_apps[app.name]=app
				# 	else:
				# 		print(app.dateTest, "is not better than", self.list_apps[app.name].dateTest)
				# 		#app.name = app.name + " "+app.dateTest
				# 		app.recent=False
				# else:
				# 	self.list_apps[app.name] = app
				self.list_apps[app.name] = app
			#except:
			else:
				a=0
		# for count in range(len(seconddf["Q2.2_1"])):
		# 	#print("aaaabeforea", app.name, app.subIAP, count)
		# 	tempo = seconddf["Q2.2_1"][count]
		# 	tempo2 = df["Q4.2"][count]
		# 	tempo3 = df["Q3.2"][count]
		# 	# print(tempo3=="Gratuit")
		# 	is_nan = (isinstance(tempo, str) and (isinstance(tempo2, str) or isinstance(tempo2, bool)) and tempo3 == "Gratuit")
		# 	if is_nan:
		# 	#if False:
		# 		if(not (tempo in self.list_apps)):
		# 			app = application.application()
		# 		else:
		# 			app = self.list_apps[tempo]
		# 			#print(app.name)
		# 		app.name=df["Q2.2_1"][count].strip()
		# 		#print(app.name,df["Q3.8"][count])
		# 		app.subIAP = self.checkSub(seconddf, count) | app.subIAP
		# 		#print("beforea", app.name, app.subIAP,count)
		# 		if (not app.name in self.list_apps):
		# 			self.list_apps[app.name] = app


	def getTruths_final(self):
		return self.list_apps