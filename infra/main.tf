# Crear main.tf (Simplificado para el ejemplo, usa el completo que te di antes)
cat <<EOF > infra/main.tf
provider "google" {
  project = var.project_id
  region  = var.region
}
# ... (Aquí iría el resto de tu código Terraform de Artifact Registry)
EOF

# Crear variables.tf
cat <<EOF > infra/variables.tf
variable "project_id" {}
variable "region" { default = "us-central1" }
EOF