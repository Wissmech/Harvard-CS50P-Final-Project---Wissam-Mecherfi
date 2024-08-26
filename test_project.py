from project import get_point, get_line, get_data

min_popularity = 6.338
max_popularity = 307.188

#obtained with this code :

'''
def main():
    with open("final_dataset.csv",newline ='',encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        max_popularity = 0
        min_popularity = 10000
        for row in reader:
            row = list(row.values())
            popularity = float(row[3])
            if popularity > max_popularity:
                max_popularity = popularity
            elif popularity < min_popularity:
                min_popularity = popularity
        print(max_popularity, min_popularity)
'''




def test_get_point():
    popularity = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
    assert get_point(11, popularity) == (5, 'easy')
    assert get_point(6, popularity) == (10, 'medium')
    assert get_point(3, popularity) == (15, 'hard')
    assert get_point(2, popularity) == (20, 'very hard')
    assert get_point(1, popularity) == (30, 'extremely hard')


def test_get_line():
    assert get_line("final_dataset.csv", 1) == ['Frankenstein', '11.32', '1931-11-21', 'Dr. Henry Frankenstein attempts to create life by assembling a creature from body parts of the deceased. Aided by his loyal misshapen assistant, Fritz, Frankenstein succeeds in animating his monster, but, confused and traumatized, it escapes into the countryside and begins to wreak havoc. Frankenstein searches for the elusive being and eventually must confront his tormented creation.', "It's alive! It's alive!"]
    assert get_line("final_dataset.csv", 0) == ['Dracula', '12.642', '1931-02-12', 'British estate agent Renfield travels to Transylvania to meet with the mysterious Count Dracula, who is interested in leasing a castle in London and is, unbeknownst to Renfield, a vampire. After Dracula enslaves Renfield and drives him to insanity, the pair sail to London together, and as Dracula begins preying on London socialites, the two become the subject of study for a supernaturalist professor, Abraham Van Helsing.', 'Listen to them. Children of the night. What music they make.']
    assert get_line("none.csv", 1) == None
    assert get_line("none.csv", -1) == None

def test_get_data():
    global min_popularity
    global max_popularity
    assert get_data("none.csv") == None
    assert type(get_data("final_dataset.csv")[0]) == str
    assert type(get_data("final_dataset.csv")[1]) == float
    assert type(get_data("final_dataset.csv")[2]) == str
    assert type(get_data("final_dataset.csv")[3]) == str
    assert type(get_data("final_dataset.csv")[4]) == str
    assert get_data("final_dataset.csv")[1] <= max_popularity and min_popularity <= get_data("final_dataset.csv")[1]


def main():
    test_get_point()
    test_get_line()
    test_get_data()


if __name__ == "__main__":
    main()
