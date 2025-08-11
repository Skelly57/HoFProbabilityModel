import os
import numpy as np

__location__ = os.path.realpath(os.path.join(os.getcwd(), os.path.dirname(__file__)))

input = open(os.path.join(__location__, 'players.csv'))

def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))

entries = []
players = {}

for x in range(497):
    entry = input.readline()
    entries.append(entry)

del entries[0]

def mass_calc(entries):
    for y in entries: 
        data = y.split(',')
        HoF_prob = -6.13866973 + 0.01518761 * float(data[1]) + 0.8198543 * float(data[2]) + 0.86635083 * float(data[3]) + 0.47040858 * float(data[4]) + 0.07101982 * float(data[5]) + 0.05829388 * float(data[6])
        HoF_prob = sigmoid(HoF_prob)
        players[data[0]] = HoF_prob

    f = open("HoF_prob.csv", "a")

    for key, value in players.items():
        string = key + ',' + str(value) + '\n'
        f.write(string)

    f.close()
    input.close()

def single_calc(data):
    HoF_prob = -6.13866973 + 0.01518761 * float(data[1]) + 0.8198543 * float(data[2]) + 0.86635083 * float(data[3]) + 0.47040858 * float(data[4]) + 0.07101982 * float(data[5]) + 0.05829388 * float(data[6])
    HoF_prob = sigmoid(HoF_prob)
    return HoF_prob

def confusion_matrix(entries):
    true_pos = 0
    true_neg = 0
    false_pos = 0
    false_neg = 0
    for y in entries:
        data = y.split(',')
        HoF_prob = single_calc(data)
        if int(data[7]) == 1:
            if HoF_prob >= 0.5:
                true_pos += 1
            else:
                print(data)
                false_pos += 1
        else:
            if HoF_prob >= 0.5:
                print(data)
                false_neg += 1
            else:
                true_neg += 1
    print("Confusion Matrix:", '\n', true_pos, ',', false_neg, '\n', false_pos, ',', true_neg, '\n')

confusion_matrix(entries)

def format_val(hof_prob):
    hof_prob *= 100
    hof_prob = "{:.3f}".format(hof_prob)
    return hof_prob

kyle_lowry_data = ["lowryky01", 25, 1, 6, 1, 0, 11.7]
jimmy_butler_data = ["butleji01", 32, 0, 6, 5, 5, 13.8]
kyrie_irving_data = ["irvinky01", 3, 1, 9, 3, 0, 10.4]
kawhi_leonard_data = ["leonaka01", 17, 2, 6, 6, 7, 13.7]
rudy_gobert_data = ["goberru01", 137, 0, 3, 4, 7, 14.4]
jayson_tatum_data = ["tatumja01", 33, 1, 6, 5, 0, 10.5]
luka_doncic_data = ["doncilu01", 59, 0, 5, 5, 0, 12]
derrick_rose_data = ["rosede01", 12, 0, 3, 1, 0, 13.1]
jaylen_brown_data = ["brownja01", 0, 1, 4, 1, 0, 5.9]
marc_gasol_data = ["gasolma01", 13, 1, 3, 2, 1, 11.5]
bill_walton_data = ["waltobi01", 15, 2, 2, 2, 2, 10.2]
jrue_holiday_data = ["holidjr01", 20, 2, 2, 0, 6, 7.1]
al_horford_data = ["horfoal01", 6, 1, 5, 1, 0, 10.9]
demar_derozan_data = ["derozde01", 55, 0, 6, 3, 0, 9.9]
lebron_james_data = ["jamesle01", 255, 4, 21, 21, 6, 20.3]

kylo_hof = single_calc(kyle_lowry_data)
kylo_hof = format_val(kylo_hof)
print("Kyle Lowry: {}%".format(kylo_hof))
jibu_hof = single_calc(jimmy_butler_data)
jibu_hof = format_val(jibu_hof)
print("Jimmy Butler: {}%".format(jibu_hof))
kyir_hof = single_calc(kyrie_irving_data)
kyir_hof = format_val(kyir_hof)
print("Kyrie Irving: {}%".format(kyir_hof))
kale_hof = single_calc(kawhi_leonard_data)
kale_hof = format_val(kale_hof)
print("Kawhi Leonard: {}%".format(kale_hof))
rugo_hof = single_calc(rudy_gobert_data)
rugo_hof = format_val(rugo_hof)
print("Rudy Gobert: {}%".format(rugo_hof))
jata_hof = single_calc(jayson_tatum_data)
jata_hof = format_val(jata_hof)
print("Jayson Tatum: {}%".format(jata_hof))
ludo_hof = single_calc(luka_doncic_data)
ludo_hof = format_val(ludo_hof)
print("Luka Doncic: {}%".format(ludo_hof))
dero_hof = single_calc(derrick_rose_data)
dero_hof = format_val(dero_hof)
print("Derrick Rose: {}%".format(dero_hof))
jabr_hof = single_calc(jaylen_brown_data)
jabr_hof = format_val(jabr_hof)
print("Jaylen Brown: {}%".format(jabr_hof))
maga_hof = single_calc(marc_gasol_data)
maga_hof = format_val(maga_hof)
print("Marc Gasol: {}%".format(maga_hof))
biwa_hof = single_calc(bill_walton_data)
biwa_hof = format_val(biwa_hof)
print("Bill Walton: {}%".format(biwa_hof))
jrho_hof = single_calc(jrue_holiday_data)
jrho_hof = format_val(jrho_hof)
print("Jrue Holiday: {}%".format(jrho_hof))
alho_hof = single_calc(al_horford_data)
alho_hof = format_val(alho_hof)
print("Al Horford: {}%".format(alho_hof))
dede_hof = single_calc(demar_derozan_data)
dede_hof = format_val(dede_hof)
print("DeMar DeRozan: {}%".format(dede_hof))
leja_hof = single_calc(lebron_james_data)
leja_hof = format_val(leja_hof)
print("LeBron James: {}%".format(leja_hof))

#My confusion matrix:
# 115, 12
# 12 , 357
#Basketball Reference CM:
# 99, 37
# 7 , 71