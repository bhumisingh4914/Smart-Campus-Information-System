import os

def scan_files():

    for root,dirs,files in os.walk("."):

        for file in files:

            print(file)

