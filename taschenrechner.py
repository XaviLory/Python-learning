print("Welcome to our Math Brain")
option = input("Please choose one of those option : A/B/C/D\n"
                "A : A ein normaler Rechner\n"
                "B : B Temperatur Umwandlung\n"
                "C : C Gewichsteinheiten\n"
                "D : D Langeneinheiten\n\n Tipp deine Auswahl hier: ")

if option == "A":
    first_number = int(input("input ur first number here:"))
    sec_number = int(input("input ur second number here:"))
    operation = input("choose the operation (+)(-)(/)(*)\n"
                    "+ : + ein normaler Rechner\n"
                    "- : - Temperatur Umwandlung\n"
                    "* : * Langeneinheiten\n"
                    "/ : / Gewichsteinheite\n\n Tipp deine Auswahl hier: ")

    if operation == "+":
        print(f"the result is : {first_number+sec_number}")
    elif operation == "-":
        print(f"the result is : {first_number-sec_number}")
    elif operation == "*":
        print(f"the result is : {first_number*sec_number}")
    elif operation == "/":
        print(f"the result is : {first_number/sec_number}")


elif option == "B":
    number = float(input("input ur number here(can be decimal):"))
    first_form = input("input ur temperatur form here(Celsius/Fahrenheit/Kelvin):")

    if first_form == "Celsius":
        celsiusto = input("convert to(Kelvin/Fahrenheit):")
        if celsiusto == "Kelvin":
            celsiustokelvin = number + 273,15
            print(f"the result is : {celsiustokelvin} ")
        elif celsiusto == "Fahrenheit":
            celsiustofahrenheit = (number * 1.8) + 32
            print(f"the result is : {celsiustofahrenheit} ")

    elif first_form == "Fahrenheit":
        fahrenheitto = input("convert to(Celsius/Kelvin):")
        if fahrenheitto == "Celsius":
            fahrenheittocelsius = (number - 32)/1.8
            print(f"the result is : {fahrenheittocelsius} ")
        elif fahrenheitto == "Kelvin":
            fahrenheittokelvin = (number - 32/1.8) + 273.15
            print(f"the result is : {fahrenheittokelvin} ")

    elif first_form == "Kelvin":
        kelvinto = input("conver to(Celsius/Fahrenheit):")
        if kelvinto == "Celsius":
            kelvintocelsius = number - 273.15
            print(f"the result is: {kelvintocelsius}")
        elif kelvinto == "Fahrenheit":
            kelvintofahrenheit = (number - 273.15) * 1.8 + 32
            print(f"the result is: {kelvintofahrenheit}")


elif option == "C":
    gewicht = float(input("Input your weight here: "))
    scale = input("kg/hg/dag/g/dg/cg/mg? ")

    if scale == "kg":
        kgto = input("kg to?(hg/dag/g/dg/cg/mg) ")
        if kgto == "hg":
            print(f"result is: {gewicht* 10} hg")
        elif kgto == "dag":
            print(f"result is: {gewicht* 100} dag")
        elif kgto == "g":
            print(f"result is: {gewicht* 1000} g")
        elif kgto == "dg":
            print(f"result is: {gewicht* 10000} dg")
        elif kgto == "cg":
            print(f"result is: {gewicht* 100000} cg")
        elif kgto == "mg":
            print(f"result is: {gewicht* 1000000} mg")

    elif scale == "hg":
        hgto = input("hg to?(kg/dag/g/dg/cg/mg) ")
        if hgto == "kg":
            print(f"result is: {gewicht / 10} kg")
        elif hgto == "dag":
            print(f"result is: {gewicht * 10} dag")
        elif hgto == "g":
            print(f"result is: {gewicht * 100} g")
        elif hgto == "dg":
            print(f"result is: {gewicht * 1000} dg")
        elif hgto == "cg":
            print(f"result is: {gewicht * 10000} cg")
        elif hgto == "mg":
            print(f"result is: {gewicht * 100000} mg")

    elif scale == "dag":
        dagto = input("dag to?(kg/hg/g/dg/cg/mg) ")
        if dagto == "kg":
            print(f"result is: {gewicht / 100} kg")
        elif dagto == "hg":
            print(f"result is: {gewicht / 10} hg")
        elif dagto == "g":
            print(f"result is: {gewicht * 10} g")
        elif dagto == "dg":
            print(f"result is: {gewicht * 100} dg")
        elif dagto == "cg":
            print(f"result is: {gewicht * 1000} cg")
        elif dagto == "mg":
            print(f"result is: {gewicht * 10000} mg")

    elif scale == "g":
        gto = input("g to?(kg/hg/dag/dg/cg/mg) ")
        if gto == "kg":
            print(f"result is: {gewicht / 1000} kg")
        elif gto == "hg":
            print(f"result is: {gewicht / 100} hg")
        elif gto == "dag":
            print(f"result is: {gewicht / 10} dag")
        elif gto == "dg":
            print(f"result is: {gewicht * 10} ")
        elif gto == "cg":
            print(f"result is: {gewicht * 100} cg")
        elif gto == "mg":
            print(f"result is: {gewicht * 1000} mg")

    elif scale == "dg":
        dgto = input("dg to?(kg/hg/dag/g/cg/mg) ")
        if dgto == "kg":
            print(f"result is: {gewicht / 10000} kg")
        elif dgto == "hg":
            print(f"result is: {gewicht / 1000} hg")
        elif dgto == "dag":
            print(f"result is: {gewicht / 100} dag")
        elif dgto == "g":
            print(f"result is: {gewicht / 10} g")
        elif dgto == "cg":
            print(f"result is: {gewicht * 10} cg")
        elif dgto == "mg":
            print(f"result is: {gewicht * 1000} mg")

    elif scale == "cg":
        cgto = input("cg to?(kg/hg/dag/g/dg/mg) ")
        if cgto == "kg":
            print(f"result is: {gewicht / 100000} kg")
        elif cgto == "hg":
            print(f"result is: {gewicht / 10000} hg")
        elif cgto == "dag":
            print(f"result is: {gewicht / 1000} dag")
        elif cgto == "g":
            print(f"result is: {gewicht / 100} g")
        elif cgto == "dg":
            print(f"result is: {gewicht / 10} dg")
        elif cgto == "mg":
            print(f"result is: {gewicht * 10} mg")

    elif scale == "mg":
        mgto = input("mg to?(kg/hg/dag/g/dg/cg) ")
        if mgto == "kg":
            print(f"result is: {gewicht / 1000000} kg")
        elif mgto == "hg":
            print(f"result is: {gewicht / 100000} hg")
        elif mgto == "dag":
            print(f"result is: {gewicht / 10000} dag")
        elif mgto == "g":
            print(f"result is: {gewicht / 1000} g")
        elif mgto == "dg":
            print(f"result is: {gewicht / 100} dg")
        elif mgto == "cg":
            print(f"result is: {gewicht / 10} mg")

elif option == "D":
    langen = float(input("Input your lenght here: "))
    scale = input("km/hm/dam/m/dm/cm/mm? ")

    if scale == "km":
        kmto = input("km to?(km/hm/dam/m/dm/cm/mm) ")
        if kmto == "hm":
            print(f"result is: {langen* 10} hm")
        elif kmto == "dam":
            print(f"result is: {langen* 100} dam")
        elif kmto == "m":
            print(f"result is: {langen* 1000} m")
        elif kmto == "dm":
            print(f"result is: {langen* 10000} dm")
        elif kmto == "cm":
            print(f"result is: {langen* 100000} cm")
        elif kmto == "mm":
            print(f"result is: {langen* 1000000} mm")

    elif scale == "hm":
        hmto = input("hm to?(km/dam/m/dm/cm/mm) ")
        if hmto == "km":
            print(f"result is: {langen / 10} km")
        elif hmto == "dam":
            print(f"result is: {langen * 10} dam")
        elif hmto == "m":
            print(f"result is: {langen * 100} m")
        elif hmto == "dm":
            print(f"result is: {langen * 1000} dm")
        elif hmto == "cm":
            print(f"result is: {langen * 10000} cm")
        elif hmto == "mm":
            print(f"result is: {langen * 100000} mm")

    elif scale == "dam":
        damto = input("dam to?(km/hm/m/dm/cm/mm) ")
        if damto == "km":
            print(f"result is: {langen / 100} km")
        elif damto == "hm":
            print(f"result is: {langen / 10} hm")
        elif damto == "m":
            print(f"result is: {langen * 10} m")
        elif damto == "dm":
            print(f"result is: {langen * 100} dm")
        elif damto == "cm":
            print(f"result is: {langen * 1000} cm")
        elif damto == "mm":
            print(f"result is: {langen * 10000} mm")

    elif scale == "m":
        mto = input("m to?(km/hm/dam/dm/cm/mm) ")
        if mto == "km":
            print(f"result is: {langen / 1000} km")
        elif mto == "hm":
            print(f"result is: {langen / 100} hm")
        elif mto == "dam":
            print(f"result is: {langen / 10} dam")
        elif mto == "dm":
            print(f"result is: {langen * 10} dm")
        elif mto == "cm":
            print(f"result is: {langen * 100} cm")
        elif mto == "mm":
            print(f"result is: {langen * 1000} mm")

    elif scale == "dm":
        dmto = input("dm to?(km/hm/dam/m/cm/mm) ")
        if dmto == "km":
            print(f"result is: {langen / 10000} km")
        elif dmto == "hm":
            print(f"result is: {langen / 1000} hm")
        elif dmto == "dam":
            print(f"result is: {langen / 100} dam")
        elif dmto == "m":
            print(f"result is: {langen / 10} m")
        elif dmto == "cg":
            print(f"result is: {langen * 10} cm")
        elif dmto == "mm":
            print(f"result is: {langen * 1000} mm")

    elif scale == "cm":
        cmto = input("cm to?(km/hm/dam/m/dm/mm) ")
        if cmto == "km":
            print(f"result is: {langen / 100000} km")
        elif cmto == "hm":
            print(f"result is: {langen / 10000} hm")
        elif cmto == "dam":
            print(f"result is: {langen / 1000} dam")
        elif cmto == "m":
            print(f"result is: {langen / 100} m")
        elif cmto == "dm":
            print(f"result is: {langen / 10} dm")
        elif cmto == "mm":
            print(f"result is: {langen * 10} mm")

    elif scale == "mm":
        mmto = input("mm to?(km/hm/dam/m/dm/cm) ")
        if mmto == "km":
            print(f"result is: {langen / 1000000} km")
        elif mmto == "hm":
            print(f"result is: {langen / 100000} hm")
        elif mmto == "dam":
            print(f"result is: {langen / 10000} dam")
        elif mmto == "m":
            print(f"result is: {langen / 1000} m")
        elif mmto == "dm":
            print(f"result is: {langen / 100} dm")
        elif mmto == "cm":
            print(f"result is: {langen / 10} mm")

