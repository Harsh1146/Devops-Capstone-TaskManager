terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0.1"
    }
  }
}

resource "docker_image" "notes_img" {
  name = "simple-devops-notes:latest"
  build {
    context = "."
  }
}

resource "docker_container" "notes_container" {
  image = docker_image.notes_img.image_id
  name  = "devops-notes-tf"
  ports {
    internal = 5000
    external = 5000
  }
}
