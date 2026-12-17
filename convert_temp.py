def convert_temperature(value, from_unit, to_unit):
    match from_unit:
        case "C":
            if to_unit == "F":
                result = (value * 1.8) + 32
                return result
            elif to_unit == "K":
                result = value + 273.15
                return result
            elif to_unit == "C":
                return value
            else:
                return None
        case "K":
            if to_unit == "F":
                result = (value - 273.15) * 1.8 + 32
                return result
            elif to_unit == "C":
                result = value - 273.15
                return result
            elif to_unit == "K":
                return value
            else:
                return None
        case "F":
            if to_unit == "K":
                result = (value - 32) / 1.8 + 273.15
                return result
            elif to_unit == "C":
                result = (value - 32) / 1.8
                return result
            elif to_unit == "F":
                return value
            else:
                return None

print(convert_temperature(100, "C", "F"))   # 212.0
print(convert_temperature(0, "K", "C"))     # -273.15
print(convert_temperature(-40, "C", "F"))   # -40.0
print(convert_temperature(20, "C", "X"))    # None
