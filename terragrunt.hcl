locals {
  policy_overrides = <<EOF
{
    "custom_tags.Category" : {
      "type" : "fixed",
      "value" : "Environment:Dev+Criticality:Normal+Role:Application"
    },
    "custom_tags.Custom6" : {
      "type" : "fixed",
      "value" : "application:databricks"
    },
    "custom_tags.Owner" :
{
      "type" : "fixed",
      "value" : "EPRID:0000+Name:team-aa+Contact:abcd@external.groups.com"
    }
}
         EOF
  }
