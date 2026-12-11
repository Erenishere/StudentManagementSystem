output "application_url" {
  value = "http://localhost:${var.host_port}"
}
output "network_name" {
  value = docker_network.student.name
}
output "volume_name" {
  value = docker_volume.student.name
}
