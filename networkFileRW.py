#!/usr/bin/env python3
#networkFileRW.py
#Pamela Brauda
#Thursday, March 3, 2022
#Update routers and switches;
#read equipment from a file, write updates & errors to file

try:
    import json
except ImportError:
    print("Error importing json module")

ROUTER_FILE = "equip_r.txt"
SWITCH_FILE = "equip_s.txt"
UPDATED_FILE = "updated.txt"
ERROR_FILE = "errors.txt"

#prompt constants
UPDATE = "\nWhich device would you like to update "
QUIT = "(enter x to quit)? "
NEW_IP = "What is the new IP address (111.111.111.111) "
SORRY = "Sorry, that is not a valid IP address\n"

#function to get valid device
def getValidDevice(routers, switches):
    validDevice = False
    while not validDevice:
        device = input(UPDATE + QUIT).lower()
        if device in routers.keys():
            return device
        elif device in switches.keys():
            return device
        elif device == 'x':
            return device
        else:
            print("That device is not in the network inventory.")

#function to get valid IP address
def getValidIP(invalidIPCount, invalidIPAddresses):
    validIP = False
    while not validIP:
        ipAddress = input(NEW_IP)
        octets = ipAddress.split('.')

        if len(octets) != 4:
            invalidIPCount += 1
            invalidIPAddresses.append(ipAddress)
            print(SORRY)
            continue

        try:
            for byte in octets:
                byte = int(byte)
                if byte < 0 or byte > 255:
                    invalidIPCount += 1
                    invalidIPAddresses.append(ipAddress)
                    print(SORRY)
                    break
            else:
                return ipAddress, invalidIPCount
        except ValueError:
            invalidIPCount += 1
            invalidIPAddresses.append(ipAddress)
            print(SORRY)

def main():
    routerFile = open(ROUTER_FILE, "r")
    switchFile = open(SWITCH_FILE, "r")

    #dictionaries
    routers = json.load(routerFile)
    switches = json.load(switchFile)

    routerFile.close()
    switchFile.close()

    #the updated dictionary holds the device name and new ip address
    updated = {}

    #list of bad addresses entered by the user
    invalidIPAddresses = []

    #accumulator variables
    devicesUpdatedCount = 0
    invalidIPCount = 0

    #flags and sentinels
    quitNow = False

    print("Network Equipment Inventory\n")
    print("\tequipment name\tIP address")

    for router, ipa in routers.items():
        print("\t" + router + "\t\t" + ipa)

    for switch, ipa in switches.items():
        print("\t" + switch + "\t\t" + ipa)

    while not quitNow:
        #function call to get valid device
        device = getValidDevice(routers, switches)

        if device == 'x':
            quitNow = True
            break

        #function call to get valid IP address
        ipAddress, invalidIPCount = getValidIP(invalidIPCount, invalidIPAddresses)

        #update device
        if 'r' in device:
            routers[device] = ipAddress
        else:
            switches[device] = ipAddress

        devicesUpdatedCount += 1
        updated[device] = ipAddress

        print(device, "was updated; the new IP address is", ipAddress)

    #user finished updating devices
    print("\nSummary:")
    print()
    print("Number of devices updated:", devicesUpdatedCount)

    updatedFile = open(UPDATED_FILE, "w")
    json.dump(updated, updatedFile, indent=4)
    updatedFile.close()

    print("Updated equipment written to file 'updated.txt'")
    print()
    print("\nNumber of invalid addresses attempted:", invalidIPCount)

    errorFile = open(ERROR_FILE, "w")
    json.dump(invalidIPAddresses, errorFile, indent=4)
    errorFile.close()

    print("List of invalid addresses written to file 'errors.txt'")

#top-level scope check
if __name__ == "__main__":
    main()



