# Consolidated 4-rule corpus differences (2026-12-04)

Assesses `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties` (target-only, source scope) across all 487 frozen ARM projects (`2cd3c5dd6d00`) against all 4 Swagger validators (`PatchBodyParametersSchema`, `ConsistentPatchProperties`, `UnSupportedPatchProperties`, and staging `PatchPropertiesCorrespondToPutProperties`).

## Delta vs prior 3-rule PR #5294 run (`20261124-qualified`)

| Project | Prior PR #5294 | Consolidated | Delta | New diagnostics |
| --- | ---: | ---: | ---: | --- |
| `specification/netapp/resource-manager/Microsoft.NetApp/NetApp` | 42 | 43 | +1 | 1 `emptyBody` (`model SnapshotPatch {}`) |
| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 11 | 16 | +5 | 4 `incompatibleType` (`identity.userAssignedIdentities: Record<unknown>` across 4 resources sharing 1 model) + 1 `nonObjectBody` (`InferenceEndpoint`) |
| `specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure` | 17 | 18 | +1 | 1 `nonObjectBody` (`TomcatWebApplications` `PatchModel = Record<unknown>`) |
| `specification/oracle/resource-manager/Oracle.Database/OracleDatabase` | 0 | 7 | +7 | 7 falsy defaults via inherited `ResourceUpdateAsync` interface |
| `specification/quota/resource-manager/Microsoft.Quota/Quota` | 1 | 2 | +1 | 1 `missingBody` (`GroupQuotaSubscriptionId` `PatchModel = void`) |
| `specification/providerhub/resource-manager/Microsoft.ProviderHub/ProviderHub` | 0 | 1 | +1 | 1 `missingBody` (`ProviderMonitorSetting` `PatchModel = void`) |

## New diagnostic targets (`incompatibleType`, `missingBody`, `nonObjectBody`, `emptyBody`)

| Kind | Project | Location | Message |
| --- | --- | --- | --- |
| `incompatibleType` | `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | `models.tsp:5735` | The type of PATCH property 'identity.userAssignedIdentities' must be compatible with the resource property. |
| `incompatibleType` | `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | `models.tsp:5735` | The type of PATCH property 'identity.userAssignedIdentities' must be compatible with the resource property. |
| `incompatibleType` | `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | `models.tsp:5735` | The type of PATCH property 'identity.userAssignedIdentities' must be compatible with the resource property. |
| `incompatibleType` | `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | `models.tsp:5735` | The type of PATCH property 'identity.userAssignedIdentities' must be compatible with the resource property. |
| `missingBody` | `specification/providerhub/resource-manager/Microsoft.ProviderHub/ProviderHub` | `ProviderMonitorSetting.tsp:42` | The PATCH operation must have a request body. |
| `missingBody` | `specification/quota/resource-manager/Microsoft.Quota/Quota` | `GroupQuotaSubscriptionId.tsp:98` | The PATCH operation must have a request body. |
| `nonObjectBody` | `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | `InferenceEndpoint.tsp:143` | The request body of a PATCH must be a model with a subset of resource properties. |
| `nonObjectBody` | `specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure` | `TomcatWebApplications.tsp:40` | The request body of a PATCH must be a model with a subset of resource properties. |
| `emptyBody` | `specification/netapp/resource-manager/Microsoft.NetApp/NetApp` | `Snapshot.tsp:116` | The PATCH request body must contain at least one updatable property. |

## All 133 projects with TypeSpec findings (zero native-only projects)

| Project | Swagger raw (4 rules) | TypeSpec raw | TypeSpec unique targets | Diff (Swagger - TypeSpec) |
| --- | ---: | ---: | ---: | ---: |
| `specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric` | 93 | 30 | 21 | 63 |
| `specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid` | 151 | 200 | 27 | -49 |
| `specification/web/resource-manager/Microsoft.Web/AppService` | 75 | 31 | 13 | 44 |
| `specification/sql/resource-manager/Microsoft.Sql/SQL` | 55 | 17 | 9 | 38 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeGallery` | 57 | 21 | 21 | 36 |
| `specification/search/resource-manager/Microsoft.Search/Search` | 8 | 39 | 28 | -31 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/Compute` | 43 | 14 | 8 | 29 |
| `specification/networkcloud/resource-manager/Microsoft.NetworkCloud/NetworkCloud` | 35 | 6 | 5 | 29 |
| `specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement` | 73 | 46 | 36 | 27 |
| `specification/informatica/resource-manager/Informatica.DataManagement/Informatica` | 4 | 24 | 20 | -20 |
| `specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration` | 20 | 1 | 1 | 19 |
| `specification/edgeorder/resource-manager/Microsoft.EdgeOrder/EdgeOrder` | 10 | 29 | 25 | -19 |
| `specification/postgresql/DBforPostgreSQL.Management` | 21 | 5 | 4 | 16 |
| `specification/recoveryservicesdatareplication/resource-manager/Microsoft.DataReplication/DataReplication` | 17 | 1 | 1 | 16 |
| `specification/support/resource-manager/Microsoft.Support/Support` | 18 | 32 | 16 | -14 |
| `specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration` | 14 | 1 | 1 | 13 |
| `specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter` | 15 | 2 | 2 | 13 |
| `specification/notificationhubs/resource-manager/Microsoft.NotificationHubs/NotificationHubs` | 44 | 57 | 30 | -13 |
| `specification/monitoringservice/resource-manager/Microsoft.Monitor/PipelineGroups` | 1 | 13 | 13 | -12 |
| `specification/netapp/resource-manager/Microsoft.NetApp/NetApp` | 55 | 43 | 31 | 12 |
| `specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery` | 31 | 19 | 16 | 12 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/AccessReview` | 14 | 3 | 3 | 11 |
| `specification/billingbenefits/resource-manager/Microsoft.BillingBenefits/BillingBenefits` | 16 | 5 | 5 | 11 |
| `specification/dnsresolver/resource-manager/Microsoft.Network/DnsResolver` | 14 | 3 | 3 | 11 |
| `specification/kubernetesruntime/resource-manager/Microsoft.KubernetesRuntime/KubernetesRuntime` | 24 | 13 | 13 | 11 |
| `specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices` | 27 | 16 | 10 | 11 |
| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations` | 12 | 2 | 2 | 10 |
| `specification/containerinstance/resource-manager/Microsoft.ContainerInstance/ContainerInstance` | 11 | 2 | 2 | 9 |
| `specification/discovery/Discovery.Management` | 10 | 1 | 1 | 9 |
| `specification/hybridcompute/resource-manager/Microsoft.HybridCompute/HybridCompute` | 10 | 1 | 1 | 9 |
| `specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto` | 33 | 25 | 25 | 8 |
| `specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData` | 14 | 6 | 6 | 8 |
| `specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault` | 18 | 10 | 10 | 8 |
| `specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure` | 10 | 18 | 18 | -8 |
| `specification/network/resource-manager/Microsoft.Network/Network/Network` | 10 | 2 | 2 | 8 |
| `specification/solutions/resource-manager/Microsoft.Solutions/Solutions` | 14 | 6 | 3 | 8 |
| `specification/app/resource-manager/Microsoft.App/ContainerApps` | 29 | 23 | 21 | 6 |
| `specification/batch/resource-manager/Microsoft.Batch/Batch` | 22 | 28 | 24 | -6 |
| `specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights` | 11 | 5 | 5 | 6 |
| `specification/servicefabricmanagedclusters/resource-manager/Microsoft.ServiceFabric/ServiceFabricManagedClusters` | 7 | 1 | 1 | 6 |
| `specification/vmware/resource-manager/Microsoft.AVS/AVS` | 13 | 7 | 7 | 6 |
| `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCI` | 6 | 1 | 1 | 5 |
| `specification/billing/resource-manager/Microsoft.Billing/Billing` | 6 | 11 | 8 | -5 |
| `specification/dashboard/resource-manager/Microsoft.Dashboard/Dashboard` | 11 | 6 | 6 | 5 |
| `specification/databox/resource-manager/Microsoft.DataBox/DataBox` | 15 | 20 | 15 | -5 |
| `specification/deviceregistry/resource-manager/Microsoft.DeviceRegistry/DeviceRegistry` | 22 | 17 | 9 | 5 |
| `specification/oracle/resource-manager/Oracle.Database/OracleDatabase` | 12 | 7 | 7 | 5 |
| `specification/automation/resource-manager/Microsoft.Automation/Automation` | 38 | 42 | 27 | -4 |
| `specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeDisk` | 10 | 6 | 5 | 4 |
| `specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB` | 12 | 8 | 8 | 4 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/MetricAlertApi` | 6 | 2 | 2 | 4 |
| `specification/programmableconnectivity/ProgrammableConnectivity.Management` | 2 | 6 | 6 | -4 |
| `specification/storage/resource-manager/Microsoft.Storage/Storage` | 27 | 23 | 21 | 4 |
| `specification/appconfiguration/resource-manager/Microsoft.AppConfiguration/AppConfiguration` | 4 | 1 | 1 | 3 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/WorkbooksApi` | 4 | 1 | 1 | 3 |
| `specification/botservice/resource-manager/Microsoft.BotService/BotService` | 13 | 16 | 14 | -3 |
| `specification/cdn/resource-manager/Microsoft.Cdn/Cdn` | 19 | 16 | 16 | 3 |
| `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/RegistryTasks` | 13 | 10 | 10 | 3 |
| `specification/datadog/resource-manager/Microsoft.Datadog/Datadog` | 7 | 4 | 4 | 3 |
| `specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration` | 9 | 6 | 4 | 3 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/AutoScaleApi` | 3 | 6 | 6 | -3 |
| `specification/recoveryservices/resource-manager/Microsoft.RecoveryServices/RecoveryServices` | 5 | 2 | 2 | 3 |
| `specification/redhatopenshift/resource-manager/Microsoft.RedHatOpenShift/hcpopenshiftclusters` | 4 | 1 | 1 | 3 |
| `specification/redisenterprise/resource-manager/Microsoft.Cache/RedisEnterprise` | 4 | 1 | 1 | 3 |
| `specification/servicefabric/resource-manager/Microsoft.ServiceFabric/ServiceFabric` | 28 | 31 | 26 | -3 |
| `specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache` | 21 | 18 | 16 | 3 |
| `specification/azuredatatransfer/resource-manager/Microsoft.AzureDataTransfer/AzureDataTransfer` | 6 | 4 | 4 | 2 |
| `specification/azurefleet/resource-manager/Microsoft.AzureFleet/AzureFleet` | 10 | 8 | 8 | 2 |
| `specification/containerstorage/resource-manager/Microsoft.ContainerStorage/ContainerStorage` | 4 | 2 | 2 | 2 |
| `specification/edge/resource-manager/Microsoft.Edge/configurationmanager` | 6 | 4 | 2 | 2 |
| `specification/extendedlocation/resource-manager/Microsoft.ExtendedLocation/CustomLocations` | 3 | 1 | 1 | 2 |
| `specification/healthbot/resource-manager/Microsoft.HealthBot/HealthBot` | 5 | 3 | 3 | 2 |
| `specification/imagebuilder/resource-manager/Microsoft.VirtualMachineImages/ImageBuilder` | 1 | 3 | 3 | -2 |
| `specification/iotoperationsmq/resource-manager/Microsoft.IoTOperationsMQ/IoTOperationsMQ` | 67 | 69 | 58 | -2 |
| `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/extensions` | 5 | 3 | 3 | 2 |
| `specification/management/resource-manager/Microsoft.Management/ManagementGroups` | 4 | 2 | 2 | 2 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/ActionGroupsApi` | 3 | 1 | 1 | 2 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/TenantActionGroups` | 3 | 1 | 1 | 2 |
| `specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers` | 10 | 8 | 8 | 2 |
| `specification/powerbidedicated/resource-manager/Microsoft.PowerBIdedicated/PowerBIDedicated` | 4 | 2 | 2 | 2 |
| `specification/purview/resource-manager/Microsoft.Purview/Purview` | 5 | 3 | 3 | 2 |
| `specification/redis/resource-manager/Microsoft.Cache/Redis` | 3 | 5 | 5 | -2 |
| `specification/relay/resource-manager/Microsoft.Relay/Relay` | 4 | 2 | 2 | 2 |
| `specification/reservations/resource-manager/Microsoft.Capacity/Reservations/Reservations` | 1 | 3 | 3 | -2 |
| `specification/resources/resource-manager/Microsoft.Resources/resources` | 7 | 5 | 3 | 2 |
| `specification/servicebus/resource-manager/Microsoft.ServiceBus/ServiceBus` | 5 | 3 | 3 | 2 |
| `specification/sphere/resource-manager/Microsoft.AzureSphere/AzureSphere` | 3 | 1 | 1 | 2 |
| `specification/storagesync/resource-manager/Microsoft.StorageSync/StorageSync` | 5 | 3 | 3 | 2 |
| `specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/TenantActivityLogAlerts` | 2 | 1 | 1 | 1 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/WorkbookTemplatesApi` | 3 | 2 | 2 | 1 |
| `specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleManagementAlerts` | 2 | 1 | 1 | 1 |
| `specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices` | 11 | 12 | 8 | -1 |
| `specification/communitytraining/resource-manager/Microsoft.Community/Community` | 2 | 1 | 1 | 1 |
| `specification/computeschedule/resource-manager/Microsoft.ComputeSchedule/ComputeSchedule` | 1 | 2 | 2 | -1 |
| `specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/Registry` | 26 | 25 | 24 | 1 |
| `specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge` | 2 | 1 | 1 | 1 |
| `specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory` | 4 | 3 | 3 | 1 |
| `specification/desktopvirtualization/resource-manager/Microsoft.DesktopVirtualization/DesktopVirtualization` | 24 | 25 | 11 | -1 |
| `specification/devopsinfrastructure/resource-manager/Microsoft.DevOpsInfrastructure/DevOpsInfrastructure` | 3 | 2 | 2 | 1 |
| `specification/domainservices/resource-manager/Microsoft.AAD/DomainServices` | 16 | 17 | 17 | -1 |
| `specification/elasticsan/resource-manager/Microsoft.ElasticSan/ElasticSan` | 8 | 9 | 9 | -1 |
| `specification/eventhub/resource-manager/Microsoft.EventHub/Eventhub` | 5 | 4 | 4 | 1 |
| `specification/fabric/resource-manager/Microsoft.Fabric/Fabric` | 4 | 3 | 3 | 1 |
| `specification/liftrqumulo/resource-manager/Qumulo.Storage/QumuloStorage` | 4 | 3 | 3 | 1 |
| `specification/maps/resource-manager/Microsoft.Maps/Maps` | 4 | 3 | 3 | 1 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/ActivityLogAlertsApi` | 2 | 1 | 1 | 1 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/LogProfilesApi` | 6 | 5 | 5 | 1 |
| `specification/monitor/resource-manager/Microsoft.Insights/Insights/ScheduledQueryRuleApi` | 1 | 2 | 2 | -1 |
| `specification/nginx/resource-manager/Nginx.NginxPlus/NginxPlus` | 4 | 3 | 3 | 1 |
| `specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw` | 16 | 17 | 17 | -1 |
| `specification/quota/resource-manager/Microsoft.Quota/Quota` | 3 | 2 | 2 | 1 |
| `specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup` | 2 | 1 | 1 | 1 |
| `specification/redhatopenshift/resource-manager/Microsoft.RedHatOpenShift/OpenShiftClusters` | 2 | 1 | 1 | 1 |
| `specification/resources/resource-manager/Microsoft.Authorization/policy` | 1 | 2 | 1 | -1 |
| `specification/signalr/resource-manager/Microsoft.SignalRService/SignalRService` | 13 | 12 | 11 | 1 |
| `specification/storagemover/resource-manager/Microsoft.StorageMover/StorageMover` | 4 | 3 | 2 | 1 |
| `specification/webpubsub/resource-manager/Microsoft.SignalRService/SignalRService` | 12 | 11 | 10 | 1 |
| `specification/apicenter/resource-manager/Microsoft.ApiCenter/ApiCenter` | 1 | 1 | 1 | 0 |
| `specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/ComponentAPIs` | 3 | 3 | 3 | 0 |
| `specification/attestation/resource-manager/Microsoft.Attestation/Attestation` | 2 | 2 | 2 | 0 |
| `specification/billingtrust/resource-manager/Microsoft.BillingTrust/BillingTrust` | 2 | 2 | 1 | 0 |
| `specification/hybridconnectivity/resource-manager/Microsoft.HybridConnectivity/HybridConnectivity` | 4 | 4 | 4 | 0 |
| `specification/maintenance/resource-manager/Microsoft.Maintenance/Maintenance` | 4 | 4 | 3 | 0 |
| `specification/newrelic/resource-manager/NewRelic.Observability/NewRelicObservability` | 2 | 2 | 2 | 0 |
| `specification/providerhub/resource-manager/Microsoft.ProviderHub/ProviderHub` | 1 | 1 | 1 | 0 |
| `specification/security/resource-manager/Microsoft.Security/Security/IoTSecurityAPI` | 3 | 3 | 3 | 0 |
| `specification/security/resource-manager/Microsoft.Security/Security/LegacySettingsAPI` | 2 | 2 | 2 | 0 |
| `specification/security/resource-manager/Microsoft.Security/Security/SecurityConnectorsAPI` | 1 | 1 | 1 | 0 |
| `specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights` | 2 | 2 | 2 | 0 |
| `specification/servicelinker/resource-manager/Microsoft.ServiceLinker/ServiceLinker` | 6 | 6 | 3 | 0 |
| `specification/standbypool/resource-manager/Microsoft.StandbyPool/StandbyPool` | 6 | 6 | 6 | 0 |
| `specification/storageactions/resource-manager/Microsoft.StorageActions/StorageActions` | 4 | 4 | 4 | 0 |
| `specification/trafficmanager/resource-manager/Microsoft.Network/TrafficManager` | 6 | 6 | 3 | 0 |
