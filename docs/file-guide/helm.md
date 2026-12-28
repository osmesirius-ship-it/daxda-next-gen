# File guide: helm

Helm chart for deploying DAXDA Guard.

Descriptions come from each file's own title, docstring or comment where it has one, otherwise from its type or contents. They report what a file says about itself; no claim in them has been verified.

[Back to the repository guide](../REPOSITORY_GUIDE.md)

## helm

| File | Description |
|---|---|
| [Chart.yaml](../../helm/Chart.yaml) | daxda-guard-helm |
| [values.yaml](../../helm/values.yaml) | YAML file |

## helm/da13-heterogeneous

| File | Description |
|---|---|
| [Chart.yaml](../../helm/da13-heterogeneous/Chart.yaml) | da13-heterogeneous |
| [values.yaml](../../helm/da13-heterogeneous/values.yaml) | Default values for da13-heterogeneous multi-cloud deployment. |

## helm/da13-heterogeneous/templates

| File | Description |
|---|---|
| [deployment.yaml](../../helm/da13-heterogeneous/templates/deployment.yaml) | {{ .Release.Name }}-scheduler |
| [service.yaml](../../helm/da13-heterogeneous/templates/service.yaml) | {{ .Release.Name }}-scheduler |

## helm/da13-validator

| File | Description |
|---|---|
| [Chart.yaml](../../helm/da13-validator/Chart.yaml) | da13-validator |
| [values.yaml](../../helm/da13-validator/values.yaml) | Default values for da13-validator. |

## helm/da13-validator/templates

| File | Description |
|---|---|
| [configmap.yaml](../../helm/da13-validator/templates/configmap.yaml) | {{ .Release.Name }}-config |
| [head-deployment.yaml](../../helm/da13-validator/templates/head-deployment.yaml) | {{ .Release.Name }}-head |
| [hpa.yaml](../../helm/da13-validator/templates/hpa.yaml) | {{ .Release.Name }}-worker-hpa |
| [ingress.yaml](../../helm/da13-validator/templates/ingress.yaml) | {{ .Release.Name }}-ingress |
| [service.yaml](../../helm/da13-validator/templates/service.yaml) | {{ .Release.Name }}-service |
| [worker-daemonset.yaml](../../helm/da13-validator/templates/worker-daemonset.yaml) | {{ .Release.Name }}-worker |

## helm/templates

| File | Description |
|---|---|
| [deployment.yaml](../../helm/templates/deployment.yaml) | {{ include "daxda-guard-helm.fullname" . / default "daxda-guard-proxy" }} |
