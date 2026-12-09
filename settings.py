class dataFrameInfo: #for import/export
	Name=""
	Developper=""
	DevCountry=""
	YearPublished=""
	NbrDownload=""
	StarCount=""
	Category=""
	ESRBGrade=""
	RewardedAds=""
	InterstitialAds=""
	Offerwall=""
	ConsummableMicrotransaction=""
	PermanentMicrotransaction=""
	Subscription=""
	MinPrice=""
	MaxPrice=""
	Leaderboard=""
	PushNotification=""

class AnalysisInspectionFileNames:
	RewardedAd = ""
	ConsummableMicrotransaction = ""
	PermanentMicrotransaction = ""
	IntersitialAds = ""
	InterstitialAdsTwo = ""
	InAppPurchase = ""
	Leaderboard = ""
	RemoveAds = ""
	fileTestOne = ""
	fileTestTwo = ""
	fileTestThree = ""
	fileTestFour = ""
	fileTestFive = ""
	fileTestSix = ""
	fileTestSeven = ""
	fileTestEight = ""
	fileTestOneBad = ""
	fileTestTwoBad = ""
	fileTestThreeBad =""
	fileTestFourBad = ""
	fileTestFiveBad = ""
	fileTestSixBad = ""
	fileTestSevenBad = ""
	fileTestEightBad = ""

	fileTestOneb = ""
	fileTestTwob = ""
	fileTestThreeb = ""
	fileTestFourb = ""
	fileTestFiveb = ""
	fileTestSixb = ""
	fileTestSevenb = ""
	fileTestEightb = ""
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
	privacy="privacyPolicy"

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
	dataSheet="Données (total)"
	secondSheet="Sheet1"

	YearPubName = "Q2.5_5"
	devName="Q2.5_4"
	TitleName="Q2.2_1"
	status="Q3.2"
	statusFree="gratuit"
	statusPaid="payant"
	VersionName="Q2.8_1"

	MicrotransactionName="Q3.8"
	AdName="Q4.3"
	adPresence="Q4.2"
	MechanicName="Q5.2"
	SocialMechanicsName="Q5.5"
	notificationPermissionName="Q6.15"
	idName="Q2.3.1"

	ConsummableMicrotransactionChecks=['Biens non durables','Monnaie','Items aléatoires']
	PermanentMicrotransactionChecks=['Biens durables','Vente de chapitres ou de sections de jeu','Retrait des publicités']
	SubMicrotransactionChecks=['abonnement']
	removeAds=['Retrait des publicités']

	RewardedAdChecks=['récompenses']
	InterstitialAdChecks=['interstitielle']
	NativeAdsChecks=['intégrée']
	OfferwallChecks=['Mur d’offres']
	InteractiveAdChecks=['interactive']

	notificationChecks=['notifications']
	notificationPermissionChecks=['notifications']

	leaderboardChecks=['classement']

class result:
	resultFile = "result.json"

class UISettings:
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

	precision="precision"
	recall="recall"
	truePositive="True positive"
	falsePositive="False positive"
	trueNegative="True negative"
	falseNegative="False negative"

	wrong="red"
	good="green"
	neutral="#fff"

class appSettings:
	GUI=False #Use GUI?
	jadx=True #was jadx used?

class AdCategories:
	rewarded="rewarded"
	Interstitial="Interstitial"
	offerwall="offerwall"
	native="native"

class generalCategories:
	dev="Développeur"
	yearPublished="Année de publication"
	download="Nombre de téléchargement"
	score="Note appréciative"
	category="Catégorie"
	ESRB="ESRB",
	privacy="Privacy policy"

class microtransaction:
	consummable="consommable"
	permanent="non-consommable"
	subscription="abonnement"
	removeAds="remove ads"

class social:
	leaderboard="leaderboard"

class stat:
	recall="rappel"
	precision="precision"

class structure:
	pushNotification="push notification"
