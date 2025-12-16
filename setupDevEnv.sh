#Install Chrome
if [ ! -f VPN_Debs_3Jan2025.zip ]; then
    echo "VPN files not found, setting up Chrome"
    if [ ! -f google-chrome-stable_current_amd64.deb ]; then
        wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
    fi
    if [ ! -f fonts-liberation_1.07.4-11_all.deb ]; then
        wget http://mirrors.kernel.org/ubuntu/pool/main/f/fonts-liberation/fonts-liberation_1.07.4-11_all.deb
    fi
    if [ ! -f libu2f-udev_1.1.10-3.2_all.deb ]; then
        wget http://ftp.us.debian.org/debian/pool/main/libu/libu2f-host/libu2f-udev_1.1.10-3.2_all.deb
    fi


    sudo apt install ./google-chrome-stable_current_amd64.deb ./fonts-liberation_1.07.4-11_all.deb ./libu2f-udev_1.1.10-3.2_all.deb
fi

unzip -n VPN_Debs_3Jan2025.zip -d vpn_debs
cd vpn_debs
sudo apt install ./*.deb

# #Install Code
# sudo apt-get install -y wget gpg
# wget -qO- https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > packages.microsoft.gpg
# sudo install -D -o root -g root -m 644 packages.microsoft.gpg /etc/apt/keyrings/packages.microsoft.gpg
# sudo sh -c 'echo "deb [arch=amd64,arm64,armhf signed-by=/etc/apt/keyrings/packages.microsoft.gpg] https://packages.microsoft.com/repos/code stable main" > /etc/apt/sources.list.d/vscode.list'
# rm -f packages.microsoft.gpg

# sudo apt install -y apt-transport-https
# sudo apt update
# sudo apt install -y code # or code-insiders

# sudo apt-get install -y net-tools
# sudo /opt/mnav/config-networking/scripts/iptablesctl disable

# # Json for C++ includes
# sudo apt-get install -y libjsoncpp-dev
# sudo ln -s /usr/include/jsoncpp/json/ /usr/include/json

# #Access to VPN
# # sudo apt install openconnect
# # openconnect --user=bagwej2 --passwd-on-stdin --protocol=nc --authenticate https://developer-amer.medtronic.com/scs

# sudo apt-get install -y virturalbox
# sudo apt-get install -y make
# sudo apt install -y devscripts
# sudo apt-get install -y debhelper

# sudo cp -v .bashrc ~/.bashrc

# ~/projs/linux_config/setupApp.sh
