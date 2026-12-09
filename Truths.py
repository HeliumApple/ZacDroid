import pandas as pd
import application

import re

import settings


class Truth:
	list_apps={}

	def checkConsummable(self,data,count):
		check=data[settings.DatabaseSettings.MicrotransactionName][count]
		checker = re.split(', | \n |,',check)
		#if("Consumable" in checker):
		if(bool(set(settings.DatabaseSettings.ConsummableMicrotransactionChecks) & set(checker))):
			return True
		else:
			return False

	def getYearPub(self,data,count):
		check=data[settings.DatabaseSettings.YearPubName][count]
		return check.strip()

	def checkPermanent(self,data,count):
		check = data[settings.DatabaseSettings.MicrotransactionName][count]
		#checker = check.split(",")
		checker = re.split(', | \n |,',check)
		if(bool(set(settings.DatabaseSettings.ConsummableMicrotransactionChecks) & set(checker))):
		#if(("Non-consumable" in checker) or ("Retrait des publicités" in checker) or("Vente du jeu complet" in checker)):
			return True
		else:
			return False

	def checkSub(self,data,count):
		check=data[settings.DatabaseSettings.MicrotransactionName][count]
		checker = re.split(', | \n |,',check)
		if(bool(set(settings.DatabaseSettings.SubMicrotransactionChecks) & set(checker))):
			return True
		else:
			return False


	def checkRewarded(self,data,count):
		check=data[settings.DatabaseSettings.AdName][count]
		checker = re.split(', | \n |,',check)
		if(bool(set(settings.DatabaseSettings.RewardedAdChecks) & set(checker))):
			return True
		else:
			return False

	def checkInterstitial(self,data,count):
		check=data[settings.DatabaseSettings.AdName][count]
		checker = re.split(', | \n |,',check)
		if(bool(set(settings.DatabaseSettings.InterstitialAdChecks) & set(checker))):
			return True
		else:
			return False

	def checkNative(self,data,count):
		check = data[settings.DatabaseSettings.AdName][count]
		checker = re.split(', | \n |,', check)
		if(bool(set(settings.DatabaseSettings.NativeAdsChecks) & set(checker))):
			return True
		else:
			return False

	def checkOfferwall(self,data,count):
		check = data[settings.DatabaseSettings.AdName][count]
		checker = re.split(', | \n |,', check)
		if(bool(set(settings.DatabaseSettings.OfferwallChecks) & set(checker))):
			return True
		else:
			return False

	def checkInteractiveAd(self,data,count):
		check = data[settings.DatabaseSettings.AdName][count]
		checker = re.split(', | \n |,', check)
		if(bool(set(settings.DatabaseSettings.InteractiveAdChecks) & set(checker))):
			return True
		else:
			return False

	def checkNotification(self,data,count):
		check = data[settings.DatabaseSettings.MechanicName][count]
		try:
			checker = re.split(', | \n |,', check)
		except:
			return False
		if(bool(set(settings.DatabaseSettings.notificationChecks) & set(checker))):
			return True
		else:
			return False

	def checkLeaderboard(self,data,count):
		check = data[settings.DatabaseSettings.SocialMechanicsName][count]
		#TODO:find what is the real error return
		try:
			checker = re.split(', | \n |,', check)
		except:
			return False
		if(bool(set(settings.DatabaseSettings.leaderboardChecks) & set(checker))):
			return True
		else:
			return False

	def checkDeveloper(self,data,count):
		check=data[settings.DatabaseSettings.devName][count]
		return check



	def loadTruth(self,file):
		data = pd.read_excel(file)
		df=pd.DataFrame(data)
		for count in range(len(df[settings.DatabaseSettings.TitleName])):

			app=application.application()
			app.name=df[settings.DatabaseSettings.TitleName][count].strip()
			app.publicationYear=df[settings.DatabaseSettings.YearPubName][count]
			app.version=df[settings.DatabaseSettings.VersionName][count]

			app.consummableIAP = self.checkConsummable(df, count)
			app.permanentIAP = self.checkPermanent(df,count)
			app.subIAP = self.checkSub(df,count)

			app.rewardedAds=self.checkRewarded(df,count)
			app.interstitialAds=self.checkInterstitial(df,count)
			app.interactiveAds=self.checkInteractiveAd(df,count)
			app.nativeAds=self.checkNative(df,count)

			app.push_notification=self.checkNotification(df,count)

			app.leaderboard=self.checkLeaderboard(df,count)
			app.shownDeveloper=self.checkDeveloper(df,count)
			self.list_apps[app.name]=app


	def getTruths(self):
		return self.list_apps


