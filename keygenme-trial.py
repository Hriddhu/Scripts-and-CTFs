#============================================================================#
#============================ARCANE CALCULATOR===============================#
#============================================================================#

import hashlib
from cryptography.fernet import Fernet
import base64



# GLOBALS --v
arcane_loop_trial = True
jump_into_full = False
full_version_code = ""

username_trial = "JOHNSON"
bUsername_trial = b"JOHNSON"

key_part_static1_trial = "academy{1n_7h3_kk3y_of_"
key_part_dynamic1_trial = "xxxxxxxx"
key_part_static2_trial = "}"
key_full_template_trial = key_part_static1_trial + key_part_dynamic1_trial + key_part_static2_trial

star_db_trial = {
  "Alpha Centauri": 4.38,
  "Barnard's Star": 5.95,
  "Luhman 16": 6.57,
  "WISE 0855-0714": 7.17,
  "Wolf 359": 7.78,
  "Lalande 21185": 8.29,
  "UV Ceti": 8.58,
  "Sirius": 8.59,
  "Ross 154": 9.69,
  "Yin Sector CL-Y d127": 9.86,
  "Duamta": 9.88,
  "Ross 248": 10.37,
  "WISE 1506+7027": 10.52,
  "Epsilon Eridani": 10.52,
  "Lacaille 9352": 10.69,
  "Ross 128": 10.94,
  "EZ Aquarii": 11.10,
  "61 Cygni": 11.37,
  "Procyon": 11.41,
  "Struve 2398": 11.64,
  "Groombridge 34": 11.73,
  "Epsilon Indi": 11.80,
  "SPF-LF 1": 11.82,
  "Tau Ceti": 11.94,
  "YZ Ceti": 12.07,
  "WISE 0350-5658": 12.09,
  "Luyten's Star": 12.39,
  "Teegarden's Star": 12.43,
  "Kapteyn's Star": 12.76,
  "Talta": 12.83,
  "Lacaille 8760": 12.88
}


def intro_trial():
    print("\n===============================================\n\
Welcome to the Arcane Calculator, " + username_trial + "!\n")    
    print("This is the trial version of Arcane Calculator.")
    print("The full version may be purchased in person near\n\
the galactic center of the Milky Way galaxy. \n\
Available while supplies last!\n\
=====================================================\n\n")


def menu_trial():
    print("___Arcane Calculator___\n\n\
Menu:\n\
(a) Estimate Astral Projection Mana Burn\n\
(b) [LOCKED] Estimate Astral Slingshot Approach Vector\n\
(c) Enter License Key\n\
(d) Exit Arcane Calculator")

    choice = input("What would you like to do, "+ username_trial +" (a/b/c/d)? ")
    
    if not validate_choice(choice):
        print("\n\nInvalid choice!\n\n")
        return
    
    if choice == "a":
        estimate_burn()
    elif choice == "b":
        locked_estimate_vector()
    elif choice == "c":
        enter_license()
    elif choice == "d":
        global arcane_loop_trial
        arcane_loop_trial = False
        print("Bye!")
    else:
        print("That choice is not valid. Please enter a single, valid \
lowercase letter choice (a/b/c/d).")


def validate_choice(menu_choice):
    if menu_choice == "a" or \
       menu_choice == "b" or \
       menu_choice == "c" or \
       menu_choice == "d":
        return True
    else:
        return False


def estimate_burn():
  print("\n\nSOL is detected as your nearest star.")
  target_system = input("To which system do you want to travel? ")

  if target_system in star_db_trial:
      ly = star_db_trial[target_system]
      mana_cost_low = ly**2
      mana_cost_high = ly**3
      print("\n"+ target_system +" will cost between "+ str(mana_cost_low) \
+" and "+ str(mana_cost_high) +" stone(s) to project to\n\n")
  else:
      # TODO : could add option to list known stars
      print("\nStar not found.\n\n")


def locked_estimate_vector():
    print("\n\nYou must buy the full version of this software to use this \
feature!\n\n")


def enter_license():
    user_key = input("\nEnter your license key: ")
    user_key = user_key.strip()

    global bUsername_trial
    
    if check_key(user_key, bUsername_trial):
        decrypt_full_version(user_key)
    else:
        print("\nKey is NOT VALID. Check your data entry.\n\n")


def check_key(key, username_trial):

    global key_full_template_trial

    if len(key) != len(key_full_template_trial):
        return False
    else:
        # Check static base key part --v
        i = 0
        for c in key_part_static1_trial:
            if key[i] != c:
                return False

            i += 1

        # TODO : test performance on toolbox container
        # Check dynamic part --v
        if key[i] != hashlib.sha256(username_trial).hexdigest()[4]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[5]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[3]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[6]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[2]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[7]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[1]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[8]:
            return False



        return True


def decrypt_full_version(key_str):

    key_base64 = base64.b64encode(key_str.encode())
    f = Fernet(key_base64)

    try:
        with open("keygenme.py", "w") as fout:
          global full_version
          global full_version_code
          full_version_code = f.decrypt(full_version)
          fout.write(full_version_code.decode())
          global arcane_loop_trial
          arcane_loop_trial = False
          global jump_into_full
          jump_into_full = True
          print("\nFull version written to 'keygenme.py'.\n\n"+ \
                 "Exiting trial version...")
    except FileExistsError:
    	sys.stderr.write("Full version of keygenme NOT written to disk, "+ \
	                  "ERROR: 'keygenme.py' file already exists.\n\n"+ \
			  "ADVICE: If this existing file is not valid, "+ \
			  "you may try deleting it and entering the "+ \
			  "license key again. Good luck")

def ui_flow():
    intro_trial()
    while arcane_loop_trial:
        menu_trial()



# Encrypted blob of full version
full_version = \
b"""
gAAAAABrFK-RgTv6EhZCRREaXnpcmjWmWAIm7sjgtriStx5oGCjrSxN4wXlZFhfHswOsGZvjvcQ9MaxuXI9eO49wOasJoF8ntBQzInBLK8Kcpx7-u-9D2oEMHE4npkx-kHQH7rTK0OxVG4RFhOXFNIfjuv0MIF_NKOGzGZ-rH0gSTo-LehVRw5TI5fQ3vnI0JPDwLn-2m3WEoUZcoPVcSScnUGEKcZodbdlve99ZG3MhD9ahOlHtJnrzRhTJy6d--B9xWNLr8uRUAs59ogp4htAOx6evFtAL4yfiC8k7yTZlFTTnoqHt-jWHMggd8R7FW7NF-uwGVDfO4ra7qwJQqvpi0YBtcxYtPa49EkIbQKWpCuf5uCSpsV0uLM-hY5fi3TeoE8CjQTwQ0rypVMAzrQUFV3LsLP9gyZUHtzLrZ8X7Q2bMko_cbbkgXHD81u9kgGTsLKOf85DcF45PPaXL_7d-lU72L-seBZEDmGMuUa5hvvrzJTtprmWV1QCEcGvFO7go4nEA6wAMp0dzS4BelvyiijH4RNynPPT8i-ejSymSrUSJ3XiLfC-_2cpX0nMpWe3mN-h3QQM9fsv_OoHbT5HE64DHoZgpyptkJDopeU1x7yH79RMsMqJHV72sIcOp1-HjuhgNCTtdnPyCZntcKZFZ7mb7J6blCKde0YHHYMNzsFOIASneyK1vmigz5rEagyNEKFOgtpaGMDHu8icWimNn8pBr38N9UW730_reDOJOR0i5SugsI0OgF3bloqW5-fJDtJxLtg4ySTdLSVO69mbHR5iS7lB42WCGLo-jj8bQSnltivSN9iyer-4WZPtsqinq3wvH-i5lBQikvGofeBNrln-T6CC7m_L6YrQeX3hJyIDYB2tUFj0rf0RGL9atPHoUkoVxRB2wLdnx2X4DrOEz9VKYdFEbLOE8pxgi0lzhNORrocM0conAg5A67Ha5MksmPqSVlmoJtjJKa-6CFgASERKPFFrBWQ4EdTvC45IFrc00m0_fiTkIl0c4M-B7TqEDvsRP3cHySmp1tVIhNE8xFfIx7GlDfij4toa9kDys3PsFA_uEuiwOIspwj7XNxYyGqXg8uIWAw1cLNbwRt0B6YsV_MvNl-_sPRHT88QIlYPldXdg7JDzz87XUG5BHKJKumvnOAhiyQhB4ys8hhYH1XGGNwtwdx8FV_YJYiC7l8puccb6wCBLEaok3hvkPq-k9AQLZeXhmJ8-TUmL3z5c8XkatoxaJSilliuUuXhqqf0cmxTaq_FN2_vxQzFNSogsN-n7-z_Pzp1vxJNdLFwIN03HzfM9VsSCY3uqsejZOsDAKkhYSahloF2KZPkibaHhCFcEi0-yFlGO1iOvoRzY-zrstaZq-zRjGEsGmUmaD1Il6RCgo91ppA65coodbbr_LwQ3PTLxwbeP7cdeUlwYIQ7JHHAlYefJhb9rEGfEc-5b1gfcN5T5zVQGibFypL7ryHaMc-bQZ3DYJIDSV72n4Seyntzh3XUk3gnrCh6ptDHBUOWV_X6X7OlWKZNDoNVdlfxHjQc5wowHn6rwVjrOupz8AFlTE-P25DHGOIIbgnkV5FTm5L17ymltd7Mqom5ea-dy9VNCN9-O_eaK3_PliTapNMN-e1rZBX45ds3oT2RPAxfnP5RXLsSi_9UZ9xfyjdkGSadDB7nCxOtXRxs5wx_1LRfYbhG9_pHg8Bt76qT13aaDZkFr-XxHBHM0lw9JW8bXVMk8CxGEQsPZ4b_WiXNjlIx5BgI0utRjVipK7BK9twwbk5GbzZ_DQIiHEQG6wDEODPL-YI_9s5mrbIfnW7XqfLYrnFVjKEbNcQu6viLy8D6-Fo5BtuCWwOUeU8fAQimSq9zK0SRFgLnNyReHylMj_q7bbh8EElL0HhG5z2rVX8q5GQf7AZr6M-dOLLe-COnW24xoqaVoSOO4Q0d780XYF_I80s1y1Rzh9JdFTJf3HWUbxPhNQI3L3QhEkUkIXgLvcSHFcPVv9iJaECQScdxG4wt1zxesyfuZ4Lmz7027Sr6xVBQ_gpUYUPHPfFRPvzvi4mPg0A1gQmHjsAhLtGs6pcONqLwVBpw40239eZNyxtd9hx2pJHkktBIn1CedjwmPple59bUttzdJ2QThYPUb34SmmPH_qiTgMo7FK_i63zjTgfqROfIFJJFFApFAtu11CfP7a1aTcGP-QQaTXwbEST7KeTDK-DemGyvV3yBW5C4QVPHhSypLrwMDTfEkMqx3XPlwE3LSlCWYtGFuM6EhW7KlIRTFbIPeCGByEdvIR5KnmD9GYCN23fGAwxj32uJfP4ogqqcZzxOThTD9n66k0q6NhQooLg0q0dXhyHrbfpTSYy3Tg9qVNedp9Rql6yEXKnzDShwG6igmu2A8VN-6TaSkvxdc6xC2GLXdLRoZ_TdHGMzGwN9_9Me_43iohZ7BczRr12LWJNflBUtJPoxyX5VSjJ7bTTyQ4weMtIeAryqN6zVAfb-Q2WPsZV2FEw7asU9-MlFwOXSGY39WAQSX3qA6usWkjQ6eFctdGvyACZavLcuYhM2_whXcbHonSmxvFVwSGhDp_WvB5Ri5PbkRI-OwxXw0Uuv-dvrnYCABJf4pA4lkU0GgQT_G5SzrqEnwbPAD5d-0j6ZGAjsPC_McLg0fGecFC_5pQ4QgOxW9W_6VnuiZ2GrMfev1-8oKB1TmyqpHdM0X6CwoPa4J3zPLocj1qMWk93saTCey2txreVc1M0FHikjMVvMpuxeZlqVH2FuzDS7-s1GEuL3x4xlowtZYZO6uuaulel0Kpfq13-Xwf_fJLMW4GZyvG4HrrwfTeh8OxXS_6IG5Ar3d4gc7q-O5GvWVAUj40XAA4fhyBUTlwMddUyCTI9tj0O4OJsY-1P4IDhL0ess1XVE9Z0FNr-21AVY2e7maI5dhpXC-u20GrEyvGOG9ZnPDZkodapmvi9U3B7JbECCnym1Cgvro6OUuVsN8-CluLHOhWl2Xxvo7W5VRLg9fq9sm8bZZZFezxEmrWm5WPYdiSbCbqx0OJU8NIMaUZKZnEfFKDzP4dOhXndoMqoE1_p_CttYgq-7WOUFPSmhwqka2anTYqP6vG_mO92ug4FFEEY_cG9SmHIQf0Vo694_mDlfQ6woWGKKBAJzg12qyMiUdQHLY6sFDSZ3B3o_9BclypEaIFlJHrPO1NN-JTOjY9j3jhtlc1whu97QP3WRqylINtpQJgKTxQnr6o1ifayPPXBQ--QHwrDk011gdsTibXR74VUSDdgYIny9MFNrt3O00FXXuxo-stRgiqsZ3xI8ROCCUr_jgSVhovbaRLQK6frwWpZPHN5OAj3dTawUZiXZ8J-tpN5p8iGbW86pX4RJ9Kd3-M24V7jji8WF99UFeUvKEigOQxo1FS-15aBAcewD8DvGlvTy6U_eHHAMefOWiaZ1whti2JJHdQjnLtmFK8W5U9lxJo-LdovDWd7uS5IsqQTRclCHxqOvc6BKhaNB1U3iYtWrJSCTVtiByXxLR39T9A7exlKXUujBbd0Uaqxhp1EtBV1yjKAHmMGv3e6WFtwVVGJFHz0m9zUIB4snFBv77kDRl6luMaW9Dmg1fbIaJ51WRQAy0vwhFgkNpJh04l7hxbo1wgvs0YODKQh4_5rUB55UnRatBHVj8jpA8xnMwCB1t8lTwCDaj4Y_3r_P78zgJRnmjJDqOfgvzOUjtdT1y2z3QApCD4zTXu8XQ5mNun_FWj3PiXlDFFRb04r8McHCfzXmtLg2gab3h5qHn1VPRrwYV7AkdfNrzrMrknygQ7pFNRypOuswa1_rB5iMpJzhG8YVwotZEEPF110Kg5uh9QQ1a6bW2pf2RtrTXPyYwkQgC1Ylamw9oCLw==
"""



# Enter main loop
ui_flow()

if jump_into_full:
   exec(full_version_code)
