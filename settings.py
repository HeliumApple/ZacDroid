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
	fileTestOnebBad = ""
	fileTestTwobBad = ""
	fileTestThreebBad =""
	fileTestFourbBad = ""
	fileTestFivebBad = ""
	fileTestSixbBad = ""
	fileTestSevenbBad = ""
	fileTestEightbBad = ""

	fileTestOnec = ""
	fileTestTwoc = ""
	fileTestThreec = ""
	fileTestFourc = ""
	fileTestFivec = ""
	fileTestSixc = ""
	fileTestSevenc = ""
	fileTestEightc = ""
	fileTestOnecBad = ""
	fileTestTwocBad = ""
	fileTestThreecBad = ""
	fileTestFourcBad =""
	fileTestFivecBad = ""
	fileTestSixcBad = ""
	fileTestSevencBad = ""
	fileTestEightcBad = ""

class JadxLocationInfo:
	#file info for decompilation performed with Jadx
	class Linux:
		manifest = "/resources/AndroidManifest.xml"
		sourceCode = "/sources"
		Resources = "/resources"

	class Windows:
		manExtension = "\\resources\\AndroidManifest.xml"
		decExtension = "\\sources"
		unpackExtension = "\\resources"

class DexLocationInfo:
	# file info for decompilation performed with Dex2Jar and Quiltflower
	class Linux:
		manifest = "/unpacked/AndroidManifest.xml"
		decExtension = "/decompiled"
		unpackExtension = "/unpacked"

	class Windows:
		manExtension = "\\unpacked\\AndroidManifest.xml"
		decExtension = "\\decompiled"
		unpackExtension = "\\unpacked"

class translation:
	translationFile="" #file containing the name of the app and their corresponding ID

class AnalysisSettings:
	mainExclusion=[]
	FileExtension=".java"#only files with this extension will be analyzed
	LineByLine=True
	AppFolder="" #folder containing the decompiled code of the apps

class AnalysisPatterns:
	NotificationPermission="S"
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
	Dataset="" #dataset file to be used
	DecompiledAppsID="" #file containing the IDs of the application to be inspected
	OutputFolder=""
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
	fileName="" #file containing the apps and their anti-features

class DataSettings:
	IAP="IAP"
	test="test"
	test2="test2"
	test3="test3"
	ads="ads"
	structure="structure"

class DatabaseSettings:
	dataSheet="" #name of the sheets used in the excel file
	secondSheet=""

	#name of the columns used for each information
	YearPubName = "Q2.5_5" #year published
	devName="Q2.5_4" #name of the dev
	TitleName="Q2.2_1" #name of the app
	status="Q3.2" #is the app free or paid?
	statusFree="" #free
	statusPaid="" #paid
	VersionName="" #version of the app

	MicrotransactionName="" #list of microtransaction types
	AdName="" #list of advert types
	adPresence="" #is there ads in the app?
	MechanicName="" #list of anti-features related to the mechanics of the apps
	SocialMechanicsName="" #Social mechanics of the app, eg: leaderboard
	notificationPermissionName="Q6.15" #Does the app have permission to send notification?
	idName="" #Id of the app

	ConsummableMicrotransactionChecks=[]
	PermanentMicrotransactionChecks=[]
	SubMicrotransactionChecks=[]
	removeAds=[]

	RewardedAdChecks=[]
	InterstitialAdChecks=[]
	NativeAdsChecks=[]
	OfferwallChecks=[]
	InteractiveAdChecks=[]

	notificationChecks=[]
	notificationPermissionChecks=[]

	leaderboardChecks=[]

class result:
	resultFile = "result.json" #name of the file that will be used to export the final data

class UISettings:
	microtransactionTab="Microtransaction"
	AdTab="Adverts"
	GeneralTab="General information"
	StructureTab="Mechanics"
	SocialTab="Social"
	TestOneTab="tests 1"
	TestTwoTab="tests 2"
	TestThreeTab="tests 3"

	selection="selection"
	analyse="analyze"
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
	rewarded=""
	Interstitial=""
	offerwall=""
	native=""

class generalCategories:
	dev=""
	yearPublished=""
	download=""
	score=""
	category=""
	ESRB="",
	privacy=""

class microtransaction:
	consummable=""
	permanent=""
	subscription=""
	removeAds=""

class social:
	leaderboard=""

class stat:
	recall="rappel"
	precision="precision"

class structure:
	pushNotification=""
