import random

class Dance:
    def Positions(self, dancers, pos):
        dancePositions = {}
        i = 1
        while not (pos == len(dancePositions)):
            position = [[], [], []]
            self.row3(dancers, position)
            self.symmetry(dancers, position)
            self.remove(position)
            if not self.isdup(dancePositions, position):
                dancePositions[i] = position
                i += 1
        return dancePositions

    def isdup(self, dict, position):
        foundDup = False
        listDiff = False
        print('dict len: ' + str(len(dict)))
        for i in range(len(dict)):
            for j in range(len(position)):
                for k in range(len(position[j])):
                    if not (position[j][k] == dict[i+1][j][k]):
                        listDiff = True
            if not listDiff:
                print('foundDup = true')
                foundDup = True
        print('foundDup = ' + str(foundDup))
        return foundDup

    def remove(self, position):
        for count in range(2):
            for i in range(position.__len__()-1):
                s= ''
                for j in range(position[i].__len__()):
                    s += position[i][j]
                if s.rstrip() == '':
                    for k in range(position[i].__len__()):
                        position[i][k] = position[i+1][k]
                        position[i+1][k] = '  '

    def convert(self, position):
        s = ''
        temp = ''
        for i in range(position.__len__()):
            for j in range(position[i].__len__()):
                temp += position[i][j]
            if temp.rstrip(' ') != '':
                s += temp
            temp = ''
        return s

    def ev(self, dancers):
        return dancers % 2 != 0


    def add0(self, position):
        position[0].append('X')
        position[1].append('  ')
        position[2].append('  ')


    def add1(self, position):
        position[1].append('X')
        position[0].append('  ')
        position[2].append('  ')


    def add2(self, position):
        position[2].append('X')
        position[0].append('  ')
        position[1].append('  ')


    def row3(self, dancers, position):
        for i in range(int(dancers/2)):
            ran = random.random()
            if ran < (1/3):
                self.add0(position)
            elif ran < (2/3):
                self.add1(position)
            else:
                self.add2(position)


    def symmetry(self, dancers, position):
        if self.ev(dancers):
            self.add0(position)
        for i in range(int(dancers/2)):
            if position[0][int(dancers/2) - 1 - i] == 'X':
                self.add0(position)
            elif position[1][int(dancers/2) - 1 - i] == 'X':
                self.add1(position)
            else:
                self.add2(position)


    def adj(self, position):
        newx = -1
        for i in range(position.__len__()):
            oldx = newx
            if position[0][i-1] == 'X':
                newx = 0
            elif position[1][i-1] == 'X':
                newx = 1
            else:
                newx = 2

            if newx == oldx:
                return True
        return False


    def samesies(self, dancers, position):
        if self.ev(dancers):
            if position[0][int(dancers/2) - 1] == 'X':
                if position[1][int(dancers/2) + 1] == 'X':
                    self.add2(position)
                else:
                    self.add1(position)
            elif position[1][int(dancers/2) - 1] == 'X':
                if position[0][int(dancers/2) + 1] == 'X':
                    self.add2(position)
                else:
                    self.add0(position)
            else:
                if position[1][int(dancers/2) + 1] == 'X':
                    self.add0(position)
                else:
                    self.add1(position)

        for i in range(int(dancers/2)):
            if position[0][i] == 'X':
                self.add0(position)
            elif position[1][i] == 'X':
                self.add1(position)
            else:
                self.add2(position)
