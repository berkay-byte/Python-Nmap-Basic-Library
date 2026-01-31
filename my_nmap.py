#we add nmap library
import nmap

#Create object 
scanner = nmap.PortScanner()

#try except for error message
try:
	#Target IP address
	ip = input(">> ")

	#Scan ip and from 0 to 1000 and -sS: TCP SYN scan, -sV: Version 
	scanner.scan(ip, arguments = '-sS -sV')

	#we check host ip state
	print(ip,":",scanner[ip].state())
	
    #we create loop and port state open
	for port in scanner[ip]['tcp'].keys() :

        #Protocol name like ftp, http ...
		name = scanner[ip]['tcp'][port]['name'] 

        #Version name like  2.2.8 
		version = scanner[ip]['tcp'][port]['version']
        
        #Product name like Apache httpd
		product =  scanner[ip]['tcp'][port]['product']
        
        #State
		state = scanner[ip]['tcp'][port]['state']
        
        #finally we print 
		print(port,state,name,product,version)

#if we wrong the anything this except print it.
except Exception as e:
	print("Error :",e)
