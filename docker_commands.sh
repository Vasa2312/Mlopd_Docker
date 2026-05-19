# Uninstall docker if it exists
sudo apt remove $(dpkg --get-selections docker.io docker-compose docker-doc podman-docker containerd runc | cut -f1)

# Add Docker's official GPG key:
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# Add the repository to Apt sources:
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/debian
Suites: $(. /etc/os-release && echo "$VERSION_CODENAME")
Components: stable
Signed-By: /etc/apt/keyrings/docker.asc
EOF

# Update apt repositories
sudo apt update

# Install docker
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# Add current user to docker group
sudo usermod -aG docker $USER
newgrp docker

# Login to dockerhub
docker login

# Stop and delete all containers
docker rm -f $(docker ps -aq)

# See existing docker images
docker ps

# Building
docker build -f Dockerfile -t [image_name] [path_to_working_dir]

# Pushing
docker login
docker tag [image_name]:latest [dockerhub_username]/[image_name]:latest
docker push [dockerhub_username]/[image_name]:latest

# Pulling
docker pull [dockerhub_username]/[image_name]:latest

# Running
docker run --rm -p [host_port]:[container_port] [image_name]