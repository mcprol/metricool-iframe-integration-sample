#!/bin/bash

# sudo is needed, as we a open a port under 1024, so ROOT permissions are mandatory
#python3 server_https.py &

# how to run the server in http mode, listening in port 8888
python3 -m http.server 8888 &
#sudo python3 -m http.server 80 &


# make sure that you has configure your /etc/hosts file:
#127.0.0.1	localhost
#127.0.0.1	iframe.metricool.local


