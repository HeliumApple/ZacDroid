import Model
import Truths
from Model import loadTranslation
from settings import dataset as data
from application import application

list_applis = []

list_Truths = {}

reals = Truths.Truth()
reals.loadTruth(data.fileName)
list_Truths = reals.getTruths()

translation = loadTranslation()

def separate(one,two):
	print("yay")