class dataFrameInfo: #for import/export
	Name="Nom"
	Developper="Développeur"
	DevCountry="Pays du développeur"
	YearPublished="Année de publication"
	NbrDownload="Nombre de téléchargements"
	StarCount="Note appréciative"
	Category="Catégorie"
	ESRBGrade="ESRB"
	RewardedAds="Publicité récompensées"
	InterstitialAds="Publicité interstitielles"
	Offerwall="Offerwall"
	ConsummableMicrotransaction="Microtransaction consumable"
	PermanentMicrotransaction="Microtransacton non consummable"
	Subscription="Abonnement"
	MinPrice="Montant minimum des micro-achats"
	MaxPrice="Montant maximum des micro-achats"
	Leaderboard="Tableaux de classement"
	PushNotification="Notifications poussées"

class AnalysisInspectionFileNames:
	RewardedAd = "TestResultFiles/spec/Filerewarded.txt"
	ConsummableMicrotransaction = "TestResultFiles/spec/Fileconsummable.txt"
	PermanentMicrotransaction = "TestResultFiles/spec/Filepermanent.txt"
	IntersitialAds = "TestResultFiles/spec/Fileinterstitial_one.txt"
	InterstitialAdsTwo = "TestResultFiles/spec/Fileinterstitial_two.txt"
	InAppPurchase = "TestResultFiles/spec/Fileiap.txt"
	Leaderboard = "TestResultFiles/spec/FileLeader.txt"
	RemoveAds = "TestResultFiles/spec/FileRemoveAds.txt"
	fileTestOne = "TestResultFiles/one/good/fileTestOne.txt"
	fileTestTwo = "TestResultFiles/one/good/fileTestTwo.txt"
	fileTestThree = "TestResultFiles/one/good/fileTestThree.txt"
	fileTestFour = "TestResultFiles/one/good/fileTestFour.txt"
	fileTestFive = "TestResultFiles/one/good/fileTestFive.txt"
	fileTestSix = "TestResultFiles/one/good/fileTestSix.txt"
	fileTestSeven = "TestResultFiles/one/good/fileTestSeven.txt"
	fileTestEight = "TestResultFiles/one/good/fileTestEight.txt"
	fileTestOneBad = "TestResultFiles/one/bad/fileTestOne.txt"
	fileTestTwoBad = "TestResultFiles/one/bad/fileTestTwo.txt"
	fileTestThreeBad ="TestResultFiles/one/bad/fileTestThree.txt"
	fileTestFourBad = "TestResultFiles/one/bad/fileTestFour.txt"
	fileTestFiveBad = "TestResultFiles/one/bad/fileTestFive.txt"
	fileTestSixBad = "TestResultFiles/one/bad/fileTestSix.txt"
	fileTestSevenBad = "TestResultFiles/one/bad/fileTestSeven.txt"
	fileTestEightBad = "TestResultFiles/one/bad/fileTestEight.txt"

	fileTestOneb = "TestResultFiles/two/good/fileTestOne.txt"
	fileTestTwob = "TestResultFiles/two/good/fileTestTwo.txt"
	fileTestThreeb = "TestResultFiles/two/good/fileTestThree.txt"
	fileTestFourb = "TestResultFiles/two/good/fileTestFour.txt"
	fileTestFiveb = "TestResultFiles/two/good/fileTestFive.txt"
	fileTestSixb = "TestResultFiles/two/good/fileTestSix.txt"
	fileTestSevenb = "TestResultFiles/two/good/fileTestSeven.txt"
	fileTestEightb = "TestResultFiles/two/good/fileTestEight.txt"
	fileTestOnebBad = "TestResultFiles/two/bad/fileTestOne.txt"
	fileTestTwobBad = "TestResultFiles/two/bad/fileTestTwo.txt"
	fileTestThreebBad ="TestResultFiles/two/bad/fileTestThree.txt"
	fileTestFourbBad = "TestResultFiles/two/bad/fileTestFour.txt"
	fileTestFivebBad = "TestResultFiles/two/bad/fileTestFive.txt"
	fileTestSixbBad = "TestResultFiles/two/bad/fileTestSix.txt"
	fileTestSevenbBad = "TestResultFiles/two/bad/fileTestSeven.txt"
	fileTestEightbBad = "TestResultFiles/two/bad/fileTestEight.txt"

	fileTestOnec = "TestResultFiles/three/good/fileTestOne.txt"
	fileTestTwoc = "TestResultFiles/three/good/fileTestTwo.txt"
	fileTestThreec = "TestResultFiles/three/good/fileTestThree.txt"
	fileTestFourc = "TestResultFiles/three/good/fileTestFour.txt"
	fileTestFivec = "TestResultFiles/three/good/fileTestFive.txt"
	fileTestSixc = "TestResultFiles/three/good/fileTestSix.txt"
	fileTestSevenc = "TestResultFiles/three/good/fileTestSeven.txt"
	fileTestEightc = "TestResultFiles/three/good/fileTestEight.txt"
	fileTestOnecBad = "TestResultFiles/three/bad/fileTestOne.txt"
	fileTestTwocBad = "TestResultFiles/three/bad/fileTestTwo.txt"
	fileTestThreecBad = "TestResultFiles/three/bad/fileTestThree.txt"
	fileTestFourcBad ="TestResultFiles/three/bad/fileTestFour.txt"
	fileTestFivecBad = "TestResultFiles/three/bad/fileTestFive.txt"
	fileTestSixcBad = "TestResultFiles/three/bad/fileTestSix.txt"
	fileTestSevencBad = "TestResultFiles/three/bad/fileTestSeven.txt"
	fileTestEightcBad = "TestResultFiles/three/bad/fileTestEight.txt"

class JadxLocationInfo:
	#file info for decompilation performed with Jadx
	class Linux:
		manifest = "/resources/AndroidManifest.xml"
		sourceCode = "/sources/com"
		Resources = "/resources"

	class Windows:
		manExtension = "\\resources\\AndroidManifest.xml"
		decExtension = "\\sources"
		unpackExtension = "\\resources"

class DexLocationInfo:
	# file info for decompilation performed with Dex2Jar and Quiltflower
	class Linux:
		manifest = "/unpacked/AndroidManifest.xml"
		decExtension = "/merged"
		unpackExtension = "/unpacked"

	class Windows:
		manExtension = "\\unpacked\\AndroidManifest.xml"
		decExtension = "\\decompiled"
		unpackExtension = "\\unpacked"

class translation:
	translationFile="extra/all_free_ids_named_translation.txt"

class AnalysisSettings:
	mainExclusion=[]
	FileExtension=".java"
	LineByLine=True
	AppFolder="../finap_apps_apk_free/decompiled_work_dir/jadx_decompiled/"

class AnalysisPatterns:
	NotificationPermission="android.permission.POST_NOTIFICATIONS"
	consummable=""
	permanentPattern=""
	subPattern=""
	rewardedPattern=""
	InterPattern=""
	removeAdPattern=""
	nativeAdsPattern=""
	pushNotificationPattern=""
	leaderboardPattern=""
	offerwallPattern=""
	test1=""
	test2=""
	test3=""
	test4=""
	test5=""
	test6=""
	test7=""
	test8=""
	test9=""
	test10=""
	test11=""
	test12=""
	test13=""
	test14=""
	test15=""
	test16=""
	test17=""
	test18=""
	test19=""
	test20=""
	test21=""
	test22=""
	test23=""
	test24=""

class Separation:
	Dataset="datasets/donne_vrai_phase_fin_whatC.xlsx"
	DecompiledAppsID="decompiled_apps_ids"
	OutputFolder="notification"
	includeFileName="include.txt"
	excludeFileName="exclude.txt"

class googlePlayScrapperSettings:
	developer="developer"
	released="released"
	realInstalls="realInstalls"
	score="score"
	genre="genre"
	contentRating="contentRating"
	title="title"
	inAppProductPrice="inAppProductPrice"

class dataset:
	fileName="datasets/donne_vrai_phase_fin_whatC.xlsx"

class DataSettings:
	IAP="IAP"
	test="test"
	test2="test2"
	test3="test3"
	ads="ads"
	structure="structure"

class DatabaseSettings:
	YearPubName = "Année de publication"
	devName="Développeur"
	TitleName="Titre du jeu (Android)"
	VersionName="Version testée"

	MicrotransactionName="Détails des microtransactions observées"
	AdName="Types de publicités "
	MechanicName="Mécaniques associées à la structure du jeu"
	SocialMechanicsName="Mécaniques associées à la sociabilité"

	ConsummableMicrotransactionChecks=["Consumable"]
	PermanentMicrotransactionChecks=["Non-consumable","Retrait des publicités","Vente du jeu complet"]
	SubMicrotransactionChecks=["Abonnement"]

	RewardedAdChecks=["Publicité rewarded Video Ads"]
	InterstitialAdChecks=["Publicité interstitielle"]
	NativeAdsChecks=["Publicité intégrée"]
	OfferwallChecks=["offerwall"]
	InteractiveAdChecks=["Publicité interactive"]

	notificationChecks=["Notifications poussées"]

	leaderboardChecks=["Tableaux de classement"]

class result:
	resultFile = "result.json"

class UIText:
	microtransactionTab="microtransaction"
	AdTab="publicités"
	GeneralTab="informations general"
	StructureTab="Structure"
	SocialTab="Social"
	TestOneTab="tests 1"
	TestTwoTab="tests 2"
	TestThreeTab="tests 3"

	selection="selection"
	analyse="analyse"
	loadResult="load results"

class appSettings:
	GUI=False #Use GUI?