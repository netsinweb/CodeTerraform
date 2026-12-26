archive = self.contract.archive
words_tmp = list()
cells = list()
for row in range(10):
    for col in range(10):
        word = archive.flip(row, col)
        words_tmp.append(word)
        print("[" + str(row) + "," + str(col) + "] " + word)
        cells.append({"row":row, "col":col, "word":word})
words = list(set(words_tmp))
pairs = list()
for i in range(len(words)):
    pair = list(filter(lambda x: x.word == words[i], cells))
    pairs.append([pair[0].row, pair[0].col, pair[1].row, pair[1].col])

transmitter = get_component("transmitter")
transmitter.connect("earth")
transmitter.transmit(self.contract.id, pairs)
