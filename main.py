# Главный файл в котором задачи вставленны как модули

import pyramid
import life_zone


def main(): # Вызов двух модулей с задачами
    pyramid.main()
    life_zone.main()

if __name__=="__main__":main()