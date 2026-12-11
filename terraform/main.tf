terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}
provider "docker" {}
resource "docker_network" "student" {
  name = "student-tf-network"
}
resource "docker_volume" "student" {
  name = "student-tf-data"
}
resource "docker_image" "student" {
  name         = var.image_name
  keep_locally = true
}
resource "docker_container" "student" {
  name  = "student-tf-web"
  image = docker_image.student.image_id
  ports {
    internal = 8000
    external = var.host_port
    ip       = "127.0.0.1"
  }
  networks_advanced {
    name = docker_network.student.name
  }
  volumes {
    volume_name    = docker_volume.student.name
    container_path = "/data"
  }
}
