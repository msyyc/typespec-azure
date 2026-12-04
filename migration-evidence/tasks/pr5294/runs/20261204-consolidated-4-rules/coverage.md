Swagger staging supplement: `e0a2c22b857b13fa8ccf318bff1c8a6beaf367e1a1210cbc71cf7161fd86d482` (explicit ARM/common Spectral staging; production observations remain separate).

# Native TypeSpec coverage analysis

Validators: `PatchBodyParametersSchema`, `ConsistentPatchProperties`, `UnSupportedPatchProperties`, `PatchPropertiesCorrespondToPutProperties`
Native rules: `@azure-tools/typespec-azure-resource-manager/no-unsafe-patch-body-properties`
Scope: `source`; partial: false.

**This is observed coverage, not an automatic equivalence decision.**
Primary counting unit: sum of raw member validator occurrences versus aligned native diagnostics, counted once.
Member-native attribution is unavailable. Test every member's semantics, including members with no observations.
Cross-validator overlap is not normalized. Equal source locations do not establish one actionable grouped violation.
JSON paths and source locations are different identity domains. One-sided projects and outliers require investigation.
Source diagnostics include all declared versions; Swagger uses the latest emitted API version.

| Measure | Value |
| --- | ---: |
| Selected / assessable projects | 487 / 487 |
| Unassessed projects | 0 |
| Validator / native / overlap projects | 361 / 133 / 133 |
| Observed validator-project coverage | 36.84210526315789 |
| Validator raw / file-independent paths | 2289 / 1171 |
| Native raw / aligned / source targets | 1429 / 1429 / 1020 |
| Native findings under project defaults | not assessed |
| Validator excess / native excess | 551 / 400 |
| Raw validator excess / raw native excess (primary) | 1075 / 215 |

## Member observations (not member-native coverage)

- PatchBodyParametersSchema: 715 raw observations; completeness not determined.
- ConsistentPatchProperties: 150 raw observations; completeness not determined.
- UnSupportedPatchProperties: 110 raw observations; completeness not determined.
- PatchPropertiesCorrespondToPutProperties: 1314 raw observations; completeness not determined.

## One-sided projects

- Validator only: `specification/agricultureplatform/AgriculturePlatform.Management`
- Validator only: `specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertProcessingRules`
- Validator only: `specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/PrometheusRuleGroups`
- Validator only: `specification/anyscale/resource-manager/Anyscale.Platform/platform`
- Validator only: `specification/apimanagement/resource-manager/Microsoft.ApiManagement/AIGateway`
- Validator only: `specification/app/resource-manager/Microsoft.App/SreAgent`
- Validator only: `specification/applink/AppLink.Management`
- Validator only: `specification/awsconnector/AccessAnalyzerAnalyzer.Management`
- Validator only: `specification/awsconnector/AcmCertificateSummary.Management`
- Validator only: `specification/awsconnector/ApiGatewayRestApi.Management`
- Validator only: `specification/awsconnector/ApiGatewayStage.Management`
- Validator only: `specification/awsconnector/AppSyncGraphqlApi.Management`
- Validator only: `specification/awsconnector/AutoScalingAutoScalingGroup.Management`
- Validator only: `specification/awsconnector/CloudFormationStack.Management`
- Validator only: `specification/awsconnector/CloudFormationStackSet.Management`
- Validator only: `specification/awsconnector/CloudFrontDistribution.Management`
- Validator only: `specification/awsconnector/CloudTrailTrail.Management`
- Validator only: `specification/awsconnector/CloudWatchAlarm.Management`
- Validator only: `specification/awsconnector/CodeBuildProject.Management`
- Validator only: `specification/awsconnector/CodeBuildSourceCredentialsInfo.Management`
- Validator only: `specification/awsconnector/ConfigServiceConfigurationRecorder.Management`
- Validator only: `specification/awsconnector/ConfigServiceConfigurationRecorderStatus.Management`
- Validator only: `specification/awsconnector/ConfigServiceDeliveryChannel.Management`
- Validator only: `specification/awsconnector/DatabaseMigrationServiceReplicationInstance.Management`
- Validator only: `specification/awsconnector/DaxCluster.Management`
- Validator only: `specification/awsconnector/DynamoDBContinuousBackupsDescription.Management`
- Validator only: `specification/awsconnector/DynamoDBTable.Management`
- Validator only: `specification/awsconnector/Ec2AccountAttribute.Management`
- Validator only: `specification/awsconnector/Ec2Address.Management`
- Validator only: `specification/awsconnector/Ec2FlowLog.Management`
- Validator only: `specification/awsconnector/Ec2Image.Management`
- Validator only: `specification/awsconnector/Ec2InstanceStatus.Management`
- Validator only: `specification/awsconnector/Ec2Ipam.Management`
- Validator only: `specification/awsconnector/Ec2KeyPair.Management`
- Validator only: `specification/awsconnector/Ec2NetworkAcl.Management`
- Validator only: `specification/awsconnector/Ec2NetworkInterface.Management`
- Validator only: `specification/awsconnector/Ec2RouteTable.Management`
- Validator only: `specification/awsconnector/Ec2SecurityGroup.Management`
- Validator only: `specification/awsconnector/Ec2Snapshot.Management`
- Validator only: `specification/awsconnector/Ec2Subnet.Management`
- Validator only: `specification/awsconnector/Ec2VPCEndpoint.Management`
- Validator only: `specification/awsconnector/Ec2VPCPeeringConnection.Management`
- Validator only: `specification/awsconnector/Ec2Volume.Management`
- Validator only: `specification/awsconnector/Ec2Vpc.Management`
- Validator only: `specification/awsconnector/EcrImageDetail.Management`
- Validator only: `specification/awsconnector/EcrRepository.Management`
- Validator only: `specification/awsconnector/EcsCluster.Management`
- Validator only: `specification/awsconnector/EcsService.Management`
- Validator only: `specification/awsconnector/EcsTaskDefinition.Management`
- Validator only: `specification/awsconnector/EfsFileSystem.Management`
- Validator only: `specification/awsconnector/EfsMountTarget.Management`
- Validator only: `specification/awsconnector/EksNodegroup.Management`
- Validator only: `specification/awsconnector/ElasticBeanstalkApplication.Management`
- Validator only: `specification/awsconnector/ElasticBeanstalkConfigurationTemplate.Management`
- Validator only: `specification/awsconnector/ElasticBeanstalkEnvironment.Management`
- Validator only: `specification/awsconnector/ElasticLoadBalancingV2Listener.Management`
- Validator only: `specification/awsconnector/ElasticLoadBalancingV2LoadBalancer.Management`
- Validator only: `specification/awsconnector/ElasticLoadBalancingV2TargetGroup.Management`
- Validator only: `specification/awsconnector/ElasticLoadBalancingv2TargetHealthDescription.Management`
- Validator only: `specification/awsconnector/EmrCluster.Management`
- Validator only: `specification/awsconnector/GuardDutyDetector.Management`
- Validator only: `specification/awsconnector/IamAccessKeyLastUsed.Management`
- Validator only: `specification/awsconnector/IamAccessKeyMetadata.Management`
- Validator only: `specification/awsconnector/IamGroup.Management`
- Validator only: `specification/awsconnector/IamInstanceProfile.Management`
- Validator only: `specification/awsconnector/IamMFADevice.Management`
- Validator only: `specification/awsconnector/IamPasswordPolicy.Management`
- Validator only: `specification/awsconnector/IamPolicyVersion.Management`
- Validator only: `specification/awsconnector/IamRole.Management`
- Validator only: `specification/awsconnector/IamServerCertificate.Management`
- Validator only: `specification/awsconnector/IamVirtualMFADevice.Management`
- Validator only: `specification/awsconnector/KmsAlias.Management`
- Validator only: `specification/awsconnector/KmsKey.Management`
- Validator only: `specification/awsconnector/LambdaFunction.Management`
- Validator only: `specification/awsconnector/LambdaFunctionCodeLocation.Management`
- Validator only: `specification/awsconnector/LightsailBucket.Management`
- Validator only: `specification/awsconnector/LightsailInstance.Management`
- Validator only: `specification/awsconnector/LogsLogGroup.Management`
- Validator only: `specification/awsconnector/LogsLogStream.Management`
- Validator only: `specification/awsconnector/LogsMetricFilter.Management`
- Validator only: `specification/awsconnector/LogsSubscriptionFilter.Management`
- Validator only: `specification/awsconnector/Macie2JobSummary.Management`
- Validator only: `specification/awsconnector/MacieAllowList.Management`
- Validator only: `specification/awsconnector/NetworkFirewallFirewall.Management`
- Validator only: `specification/awsconnector/NetworkFirewallFirewallPolicy.Management`
- Validator only: `specification/awsconnector/NetworkFirewallRuleGroup.Management`
- Validator only: `specification/awsconnector/OpenSearchDomainStatus.Management`
- Validator only: `specification/awsconnector/OrganizationsAccount.Management`
- Validator only: `specification/awsconnector/OrganizationsOrganization.Management`
- Validator only: `specification/awsconnector/RdsDBCluster.Management`
- Validator only: `specification/awsconnector/RdsDBInstance.Management`
- Validator only: `specification/awsconnector/RdsDBSnapshot.Management`
- Validator only: `specification/awsconnector/RdsDBSnapshotAttributesResult.Management`
- Validator only: `specification/awsconnector/RdsEventSubscription.Management`
- Validator only: `specification/awsconnector/RdsExportTask.Management`
- Validator only: `specification/awsconnector/RedshiftCluster.Management`
- Validator only: `specification/awsconnector/RedshiftClusterParameterGroup.Management`
- Validator only: `specification/awsconnector/Route53DomainsDomainSummary.Management`
- Validator only: `specification/awsconnector/Route53HostedZone.Management`
- Validator only: `specification/awsconnector/Route53ResourceRecordSet.Management`
- Validator only: `specification/awsconnector/S3AccessControlPolicy.Management`
- Validator only: `specification/awsconnector/S3AccessPoint.Management`
- Validator only: `specification/awsconnector/S3Bucket.Management`
- Validator only: `specification/awsconnector/S3BucketPolicy.Management`
- Validator only: `specification/awsconnector/S3ControlMultiRegionAccessPointPolicyDocument.Management`
- Validator only: `specification/awsconnector/SageMakerApp.Management`
- Validator only: `specification/awsconnector/SageMakerNotebookInstanceSummary.Management`
- Validator only: `specification/awsconnector/SecretsManagerResourcePolicy.Management`
- Validator only: `specification/awsconnector/SecretsManagerSecret.Management`
- Validator only: `specification/awsconnector/SnsSubscription.Management`
- Validator only: `specification/awsconnector/SnsTopic.Management`
- Validator only: `specification/awsconnector/SqsQueue.Management`
- Validator only: `specification/awsconnector/SsmInstanceInformation.Management`
- Validator only: `specification/awsconnector/SsmParameter.Management`
- Validator only: `specification/awsconnector/SsmResourceComplianceSummaryItem.Management`
- Validator only: `specification/awsconnector/WafWebACLSummary.Management`
- Validator only: `specification/awsconnector/Wafv2LoggingConfiguration.Management`
- Validator only: `specification/azuredependencymap/resource-manager/Microsoft.DependencyMap/DependencyMap`
- Validator only: `specification/azurelargeinstance/resource-manager/Microsoft.AzureLargeInstance/AzureLargeInstance`
- Validator only: `specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement`
- Validator only: `specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCIVM`
- Validator only: `specification/cdn/resource-manager/Microsoft.Cdn/EdgeActions`
- Validator only: `specification/chaos/resource-manager/Microsoft.Chaos/Chaos`
- Validator only: `specification/cloudhealth/resource-manager/Microsoft.CloudHealth/CloudHealth`
- Validator only: `specification/codesigning/resource-manager/Microsoft.CodeSigning/CodeSigning`
- Validator only: `specification/communication/resource-manager/Microsoft.Communication/Communication`
- Validator only: `specification/compute/resource-manager/Microsoft.Compute/Bulkactions`
- Validator only: `specification/compute/resource-manager/Microsoft.Compute/WorkloadManager`
- Validator only: `specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger`
- Validator only: `specification/confluent/resource-manager/Microsoft.Confluent/Confluent`
- Validator only: `specification/connectedcache/resource-manager/Microsoft.ConnectedCache/ConnectedCache`
- Validator only: `specification/containerservice/resource-manager/Microsoft.ContainerService/aimanager`
- Validator only: `specification/containerservice/resource-manager/Microsoft.ContainerService/aks`
- Validator only: `specification/containerservice/resource-manager/Microsoft.ContainerService/fleet`
- Validator only: `specification/containerservice/resource-manager/Microsoft.ContainerService/nodecustomization`
- Validator only: `specification/containerservice/resource-manager/Microsoft.ContainerService/preparedimagespecification`
- Validator only: `specification/contosowidgetmanager/Contoso.Management`
- Validator only: `specification/databasefleetmanager/resource-manager/Microsoft.DatabaseFleetManager/DatabaseFleetManager`
- Validator only: `specification/databasewatcher/resource-manager/Microsoft.DatabaseWatcher/DatabaseWatcher`
- Validator only: `specification/databricks/resource-manager/Microsoft.Databricks/Databricks`
- Validator only: `specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection`
- Validator only: `specification/dell/resource-manager/Dell.Storage/DellStorage`
- Validator only: `specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub`
- Validator only: `specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices`
- Validator only: `specification/deviceupdate/resource-manager/Microsoft.DeviceUpdate/DuDeviceRegistry`
- Validator only: `specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs`
- Validator only: `specification/dns/resource-manager/Microsoft.Network/Dns`
- Validator only: `specification/durabletask/resource-manager/Microsoft.DurableTask/DurableTask`
- Validator only: `specification/dynatrace/resource-manager/Dynatrace.Observability/DynatraceObservability`
- Validator only: `specification/edge/resource-manager/Microsoft.Edge/configurations`
- Validator only: `specification/edge/resource-manager/Microsoft.Edge/disconnectedOperations`
- Validator only: `specification/elastic/resource-manager/Microsoft.Elastic/Elastic`
- Validator only: `specification/ews/resource-manager/Microsoft.SecretSyncController/SecretSyncController`
- Validator only: `specification/fileshares/resource-manager/Microsoft.FileShares/FileShares`
- Validator only: `specification/fist/resource-manager/Microsoft.IoTFirmwareDefense/IoTFirmwareDefense`
- Validator only: `specification/frontdoor/resource-manager/Microsoft.Network/FrontDoor`
- Validator only: `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/BigQueryDataset`
- Validator only: `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/CloudFunction`
- Validator only: `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/SQLAdminInstances`
- Validator only: `specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket`
- Validator only: `specification/github-network/resource-manager/GitHub.Network/GitHubNetwork`
- Validator only: `specification/hanaonazure/resource-manager/Microsoft.HanaOnAzure/HanaOnAzure`
- Validator only: `specification/hardwaresecuritymodules/resource-manager/Microsoft.HardwareSecurityModules/HardwareSecurityModules`
- Validator only: `specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight`
- Validator only: `specification/healthcareapis/resource-manager/Microsoft.HealthcareApis/HealthcareApis`
- Validator only: `specification/healthdataaiservices/resource-manager/Microsoft.HealthDataAIServices/HealthDataAIServices`
- Validator only: `specification/help/resource-manager/Microsoft.Help/Help`
- Validator only: `specification/horizondb/resource-manager/Microsoft.HorizonDb/HorizonDb`
- Validator only: `specification/hybridaks/resource-manager/Microsoft.HybridContainerService/HybridContainerService`
- Validator only: `specification/hybridkubernetes/resource-manager/Microsoft.Kubernetes/HybridKubernetes`
- Validator only: `specification/iothub/resource-manager/Microsoft.Devices/IoTHub`
- Validator only: `specification/iotoperations/resource-manager/Microsoft.IoTOperations/IoTOperations`
- Validator only: `specification/iotoperationsdataprocessor/resource-manager/Microsoft.IoTOperationsDataProcessor/IoTOperationsDataProcessor`
- Validator only: `specification/iotoperationsorchestrator/resource-manager/Microsoft.IoTOperationsOrchestrator/IoTOperationsOrchestrator`
- Validator only: `specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/privateLinkScopes`
- Validator only: `specification/liftrarize/resource-manager/ArizeAi.ObservabilityEval/ObservabilityEval`
- Validator only: `specification/liftrastronomer/resource-manager/Astronomer.Astro/AstronomerAstro`
- Validator only: `specification/liftrcommvault/Commvault.ContentStore.Management`
- Validator only: `specification/liftrhyperexecute/resource-manager/LambdaTest.HyperExecute/HyperExecute`
- Validator only: `specification/liftrmongodb/resource-manager/MongoDB.Atlas/MongoDBAtlas`
- Validator only: `specification/liftrpinecone/resource-manager/Pinecone.VectorDb/PineconeVectorDb`
- Validator only: `specification/liftrweightsandbiases/resource-manager/Microsoft.WeightsAndBiases/WeightsAndBiases`
- Validator only: `specification/loadtestservice/resource-manager/Microsoft.LoadTestService/loadtesting`
- Validator only: `specification/loadtestservice/resource-manager/Microsoft.LoadTestService/playwright`
- Validator only: `specification/logic/resource-manager/Microsoft.Logic/Logic`
- Validator only: `specification/managedoperations/ManagedOps.Management`
- Validator only: `specification/management/resource-manager/Microsoft.Management/ServiceGroups`
- Validator only: `specification/manufacturingplatform/Manufacturingplatform.Management`
- Validator only: `specification/migrate/resource-manager/Microsoft.Migrate/AssessmentProjects`
- Validator only: `specification/mission/resource-manager/Microsoft.Mission/Mission`
- Validator only: `specification/mongocluster/resource-manager/Microsoft.DocumentDB/MongoCluster`
- Validator only: `specification/monitor/resource-manager/Microsoft.Insights/Insights/DataCollectionApi`
- Validator only: `specification/monitor/resource-manager/Microsoft.Insights/Insights/PrivateLinkScopesApi`
- Validator only: `specification/monitoringservice/resource-manager/Microsoft.Monitor/Accounts`
- Validator only: `specification/monitoringservice/resource-manager/Microsoft.Monitor/Agents`
- Validator only: `specification/msi/resource-manager/Microsoft.ManagedIdentity/ManagedIdentity`
- Validator only: `specification/napster/Napster.CompanionAPI.Management`
- Validator only: `specification/onlineexperimentation/resource-manager/Microsoft.OnlineExperimentation/OnlineExperimentation`
- Validator only: `specification/orbitalplanetarycomputer/Orbital.Management`
- Validator only: `specification/peering/resource-manager/Microsoft.Peering/Peering`
- Validator only: `specification/platformvalidation/resource-manager/Microsoft.PlatformValidation/PlatformValidation`
- Validator only: `specification/playwrighttesting/PlaywrightTesting.Management`
- Validator only: `specification/portal/resource-manager/Microsoft.Portal/Portal`
- Validator only: `specification/postgresqlhsc/resource-manager/Microsoft.DBforPostgreSQL/PostgresqlHsc`
- Validator only: `specification/powerplatform/resource-manager/Microsoft.PowerPlatform/PowerPlatform`
- Validator only: `specification/privatetrafficmanager/resource-manager/Microsoft.Network/PrivateTrafficManager`
- Validator only: `specification/programenrollment/resource-manager/Microsoft.ProgramEnrollment/ProgramEnrollment`
- Validator only: `specification/purestorage/resource-manager/PureStorage.Block/PureStorageBlock`
- Validator only: `specification/quantum/resource-manager/Microsoft.Quantum/Quantum`
- Validator only: `specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector`
- Validator only: `specification/resourcegraph/resource-manager/Microsoft.ResourceGraph/ResourceGraph/GraphQueryApi`
- Validator only: `specification/resources/resource-manager/Microsoft.Resources/deploymentScripts`
- Validator only: `specification/scvmm/resource-manager/Microsoft.ScVmm/ScVmm`
- Validator only: `specification/security/resource-manager/Microsoft.Security/Security/AutomationsAPI`
- Validator only: `specification/security/resource-manager/Microsoft.Security/Security/PrivateLinksAPI`
- Validator only: `specification/security/resource-manager/Microsoft.Security/Security/SecurityConnectorsDevOpsAPI`
- Validator only: `specification/security/resource-manager/Microsoft.Security/Security/ServiceEntitlementSettingsAPI`
- Validator only: `specification/security/resource-manager/Microsoft.Security/Security/ServiceEntitlementsAPI`
- Validator only: `specification/servicenetworking/resource-manager/Microsoft.ServiceNetworking/ServiceNetworking`
- Validator only: `specification/sovereign/resource-manager/Microsoft.Sovereign/Sovereign`
- Validator only: `specification/splitio/SplitIO.Experimentation.Management`
- Validator only: `specification/sqlvirtualmachine/resource-manager/Microsoft.SqlVirtualMachine/SqlVirtualMachine`
- Validator only: `specification/storagediscovery/resource-manager/Microsoft.StorageDiscovery/StorageDiscovery`
- Validator only: `specification/verifiedid/resource-manager/Microsoft.VerifiedId/VerifiedId`
- Validator only: `specification/widget/resource-manager/Microsoft.Widget/Widget`
- Validator only: `specification/workloads/resource-manager/Microsoft.Workloads/SAPDiscoverySites`
- Validator only: `specification/workloads/resource-manager/Microsoft.Workloads/SAPVirtualInstance`
- Validator only: `specification/workloads/resource-manager/Microsoft.Workloads/monitors`

## Unassessed projects


## Diagnostic outliers

| Project | Validator raw | Native aligned | Raw difference | Validator paths | Native targets | Location difference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| specification/managednetworkfabric/resource-manager/Microsoft.ManagedNetworkFabric/ManagedNetworkFabric | 93 | 30 | 63 | 23 | 21 | 2 |
| specification/eventgrid/resource-manager/Microsoft.EventGrid/EventGrid | 151 | 200 | -49 | 61 | 27 | 34 |
| specification/web/resource-manager/Microsoft.Web/AppService | 75 | 31 | 44 | 22 | 13 | 9 |
| specification/sql/resource-manager/Microsoft.Sql/SQL | 55 | 17 | 38 | 28 | 9 | 19 |
| specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeGallery | 57 | 21 | 36 | 17 | 21 | -4 |
| specification/search/resource-manager/Microsoft.Search/Search | 8 | 39 | -31 | 3 | 28 | -25 |
| specification/compute/resource-manager/Microsoft.Compute/Compute/Compute | 43 | 14 | 29 | 25 | 8 | 17 |
| specification/networkcloud/resource-manager/Microsoft.NetworkCloud/NetworkCloud | 35 | 6 | 29 | 21 | 5 | 16 |
| specification/apimanagement/resource-manager/Microsoft.ApiManagement/ApiManagement | 73 | 46 | 27 | 32 | 36 | -4 |
| specification/mission/resource-manager/Microsoft.Mission/Mission | 26 | 0 | 26 | 9 | 0 | 9 |
| specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCIVM | 21 | 0 | 21 | 13 | 0 | 13 |
| specification/informatica/resource-manager/Informatica.DataManagement/Informatica | 4 | 24 | -20 | 2 | 20 | -18 |
| specification/edgeorder/resource-manager/Microsoft.EdgeOrder/EdgeOrder | 10 | 29 | -19 | 5 | 25 | -20 |
| specification/domainregistration/resource-manager/Microsoft.DomainRegistration/DomainRegistration | 20 | 1 | 19 | 3 | 1 | 2 |
| specification/recoveryservicesdatareplication/resource-manager/Microsoft.DataReplication/DataReplication | 17 | 1 | 16 | 5 | 1 | 4 |
| specification/postgresql/DBforPostgreSQL.Management | 21 | 5 | 16 | 2 | 4 | -2 |
| specification/support/resource-manager/Microsoft.Support/Support | 18 | 32 | -14 | 4 | 16 | -12 |
| specification/notificationhubs/resource-manager/Microsoft.NotificationHubs/NotificationHubs | 44 | 57 | -13 | 7 | 30 | -23 |
| specification/devtestlabs/resource-manager/Microsoft.DevTestLab/DevTestLabs | 13 | 0 | 13 | 13 | 0 | 13 |
| specification/devcenter/resource-manager/Microsoft.DevCenter/DevCenter | 15 | 2 | 13 | 9 | 2 | 7 |
| specification/certificateregistration/resource-manager/Microsoft.CertificateRegistration/CertificateRegistration | 14 | 1 | 13 | 5 | 1 | 4 |
| specification/monitoringservice/resource-manager/Microsoft.Monitor/PipelineGroups | 1 | 13 | -12 | 1 | 13 | -12 |
| specification/netapp/resource-manager/Microsoft.NetApp/NetApp | 55 | 43 | 12 | 21 | 31 | -10 |
| specification/recoveryservicessiterecovery/resource-manager/Microsoft.RecoveryServices/SiteRecovery | 31 | 19 | 12 | 12 | 16 | -4 |
| specification/kubernetesruntime/resource-manager/Microsoft.KubernetesRuntime/KubernetesRuntime | 24 | 13 | 11 | 2 | 13 | -11 |
| specification/dnsresolver/resource-manager/Microsoft.Network/DnsResolver | 14 | 3 | 11 | 11 | 3 | 8 |
| specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices | 27 | 16 | 11 | 13 | 10 | 3 |
| specification/billingbenefits/resource-manager/Microsoft.BillingBenefits/BillingBenefits | 16 | 5 | 11 | 7 | 5 | 2 |
| specification/authorization/resource-manager/Microsoft.Authorization/Authorization/AccessReview | 14 | 3 | 11 | 3 | 3 | 0 |
| specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/fluxConfigurations | 12 | 2 | 10 | 1 | 2 | -1 |
| specification/postgresqlhsc/resource-manager/Microsoft.DBforPostgreSQL/PostgresqlHsc | 10 | 0 | 10 | 1 | 0 | 1 |
| specification/discovery/Discovery.Management | 10 | 1 | 9 | 9 | 1 | 8 |
| specification/hybridcompute/resource-manager/Microsoft.HybridCompute/HybridCompute | 10 | 1 | 9 | 7 | 1 | 6 |
| specification/containerinstance/resource-manager/Microsoft.ContainerInstance/ContainerInstance | 11 | 2 | 9 | 6 | 2 | 4 |
| specification/azure-kusto/resource-manager/Microsoft.Kusto/Kusto | 33 | 25 | 8 | 14 | 25 | -11 |
| specification/migrate/resource-manager/Microsoft.OffAzure/OffAzure | 10 | 18 | -8 | 10 | 18 | -8 |
| specification/solutions/resource-manager/Microsoft.Solutions/Solutions | 14 | 6 | 8 | 8 | 3 | 5 |
| specification/keyvault/resource-manager/Microsoft.KeyVault/KeyVault | 18 | 10 | 8 | 6 | 10 | -4 |
| specification/azurearcdata/resource-manager/Microsoft.AzureArcData/AzureArcData | 14 | 6 | 8 | 9 | 6 | 3 |
| specification/network/resource-manager/Microsoft.Network/Network/Network | 10 | 2 | 8 | 5 | 2 | 3 |
| specification/scvmm/resource-manager/Microsoft.ScVmm/ScVmm | 7 | 0 | 7 | 6 | 0 | 6 |
| specification/horizondb/resource-manager/Microsoft.HorizonDb/HorizonDb | 7 | 0 | 7 | 2 | 0 | 2 |
| specification/batch/resource-manager/Microsoft.Batch/Batch | 22 | 28 | -6 | 4 | 24 | -20 |
| specification/containerservice/resource-manager/Microsoft.ContainerService/aks | 6 | 0 | 6 | 6 | 0 | 6 |
| specification/servicefabricmanagedclusters/resource-manager/Microsoft.ServiceFabric/ServiceFabricManagedClusters | 7 | 1 | 6 | 7 | 1 | 6 |
| specification/app/resource-manager/Microsoft.App/ContainerApps | 29 | 23 | 6 | 17 | 21 | -4 |
| specification/dynatrace/resource-manager/Dynatrace.Observability/DynatraceObservability | 6 | 0 | 6 | 2 | 0 | 2 |
| specification/operationalinsights/resource-manager/Microsoft.OperationalInsights/OperationalInsights | 11 | 5 | 6 | 7 | 5 | 2 |
| specification/vmware/resource-manager/Microsoft.AVS/AVS | 13 | 7 | 6 | 6 | 7 | -1 |
| specification/databox/resource-manager/Microsoft.DataBox/DataBox | 15 | 20 | -5 | 3 | 15 | -12 |
| specification/deviceregistry/resource-manager/Microsoft.DeviceRegistry/DeviceRegistry | 22 | 17 | 5 | 16 | 9 | 7 |
| specification/healthcareapis/resource-manager/Microsoft.HealthcareApis/HealthcareApis | 5 | 0 | 5 | 5 | 0 | 5 |
| specification/azurestackhci/resource-manager/Microsoft.AzureStackHCI/StackHCI | 6 | 1 | 5 | 5 | 1 | 4 |
| specification/billing/resource-manager/Microsoft.Billing/Billing | 6 | 11 | -5 | 4 | 8 | -4 |
| specification/oracle/resource-manager/Oracle.Database/OracleDatabase | 12 | 7 | 5 | 10 | 7 | 3 |
| specification/containerservice/resource-manager/Microsoft.ContainerService/fleet | 5 | 0 | 5 | 2 | 0 | 2 |
| specification/fileshares/resource-manager/Microsoft.FileShares/FileShares | 5 | 0 | 5 | 2 | 0 | 2 |
| specification/playwrighttesting/PlaywrightTesting.Management | 5 | 0 | 5 | 1 | 0 | 1 |
| specification/dashboard/resource-manager/Microsoft.Dashboard/Dashboard | 11 | 6 | 5 | 6 | 6 | 0 |
| specification/storage/resource-manager/Microsoft.Storage/Storage | 27 | 23 | 4 | 11 | 21 | -10 |
| specification/compute/resource-manager/Microsoft.Compute/WorkloadManager | 4 | 0 | 4 | 4 | 0 | 4 |
| specification/connectedcache/resource-manager/Microsoft.ConnectedCache/ConnectedCache | 4 | 0 | 4 | 4 | 0 | 4 |
| specification/programmableconnectivity/ProgrammableConnectivity.Management | 2 | 6 | -4 | 2 | 6 | -4 |
| specification/security/resource-manager/Microsoft.Security/Security/SecurityConnectorsDevOpsAPI | 4 | 0 | 4 | 4 | 0 | 4 |
| specification/servicenetworking/resource-manager/Microsoft.ServiceNetworking/ServiceNetworking | 4 | 0 | 4 | 4 | 0 | 4 |
| specification/workloads/resource-manager/Microsoft.Workloads/SAPVirtualInstance | 4 | 0 | 4 | 4 | 0 | 4 |
| specification/cdn/resource-manager/Microsoft.Cdn/EdgeActions | 4 | 0 | 4 | 3 | 0 | 3 |
| specification/communication/resource-manager/Microsoft.Communication/Communication | 4 | 0 | 4 | 3 | 0 | 3 |
| specification/compute/resource-manager/Microsoft.Compute/Compute/ComputeDisk | 10 | 6 | 4 | 7 | 5 | 2 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/DataCollectionApi | 4 | 0 | 4 | 2 | 0 | 2 |
| specification/agricultureplatform/AgriculturePlatform.Management | 4 | 0 | 4 | 1 | 0 | 1 |
| specification/automation/resource-manager/Microsoft.Automation/Automation | 38 | 42 | -4 | 28 | 27 | 1 |
| specification/cosmos-db/resource-manager/Microsoft.DocumentDB/DocumentDB | 12 | 8 | 4 | 9 | 8 | 1 |
| specification/hybridkubernetes/resource-manager/Microsoft.Kubernetes/HybridKubernetes | 4 | 0 | 4 | 1 | 0 | 1 |
| specification/loadtestservice/resource-manager/Microsoft.LoadTestService/playwright | 4 | 0 | 4 | 1 | 0 | 1 |
| specification/manufacturingplatform/Manufacturingplatform.Management | 4 | 0 | 4 | 1 | 0 | 1 |
| specification/resources/resource-manager/Microsoft.Resources/deploymentScripts | 4 | 0 | 4 | 1 | 0 | 1 |
| specification/splitio/SplitIO.Experimentation.Management | 4 | 0 | 4 | 1 | 0 | 1 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/MetricAlertApi | 6 | 2 | 4 | 2 | 2 | 0 |
| specification/servicefabric/resource-manager/Microsoft.ServiceFabric/ServiceFabric | 28 | 31 | -3 | 6 | 26 | -20 |
| specification/storagecache/resource-manager/Microsoft.StorageCache/StorageCache | 21 | 18 | 3 | 8 | 16 | -8 |
| specification/botservice/resource-manager/Microsoft.BotService/BotService | 13 | 16 | -3 | 8 | 14 | -6 |
| specification/cdn/resource-manager/Microsoft.Cdn/Cdn | 19 | 16 | 3 | 10 | 16 | -6 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/AutoScaleApi | 3 | 6 | -3 | 2 | 6 | -4 |
| specification/azureresiliencemanagement/resource-manager/Microsoft.AzureResilienceManagement/AzureResilienceManagement | 3 | 0 | 3 | 3 | 0 | 3 |
| specification/chaos/resource-manager/Microsoft.Chaos/Chaos | 3 | 0 | 3 | 3 | 0 | 3 |
| specification/datamigration/resource-manager/Microsoft.DataMigration/DataMigration | 9 | 6 | 3 | 7 | 4 | 3 |
| specification/hardwaresecuritymodules/resource-manager/Microsoft.HardwareSecurityModules/HardwareSecurityModules | 3 | 0 | 3 | 3 | 0 | 3 |
| specification/iotoperationsdataprocessor/resource-manager/Microsoft.IoTOperationsDataProcessor/IoTOperationsDataProcessor | 3 | 0 | 3 | 3 | 0 | 3 |
| specification/iotoperationsorchestrator/resource-manager/Microsoft.IoTOperationsOrchestrator/IoTOperationsOrchestrator | 3 | 0 | 3 | 3 | 0 | 3 |
| specification/purestorage/resource-manager/PureStorage.Block/PureStorageBlock | 3 | 0 | 3 | 3 | 0 | 3 |
| specification/redisenterprise/resource-manager/Microsoft.Cache/RedisEnterprise | 4 | 1 | 3 | 4 | 1 | 3 |
| specification/workloads/resource-manager/Microsoft.Workloads/SAPDiscoverySites | 3 | 0 | 3 | 3 | 0 | 3 |
| specification/applink/AppLink.Management | 3 | 0 | 3 | 2 | 0 | 2 |
| specification/azurelargeinstance/resource-manager/Microsoft.AzureLargeInstance/AzureLargeInstance | 3 | 0 | 3 | 2 | 0 | 2 |
| specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/RegistryTasks | 13 | 10 | 3 | 8 | 10 | -2 |
| specification/apimanagement/resource-manager/Microsoft.ApiManagement/AIGateway | 3 | 0 | 3 | 1 | 0 | 1 |
| specification/appconfiguration/resource-manager/Microsoft.AppConfiguration/AppConfiguration | 4 | 1 | 3 | 2 | 1 | 1 |
| specification/fist/resource-manager/Microsoft.IoTFirmwareDefense/IoTFirmwareDefense | 3 | 0 | 3 | 1 | 0 | 1 |
| specification/monitoringservice/resource-manager/Microsoft.Monitor/Agents | 3 | 0 | 3 | 1 | 0 | 1 |
| specification/recoveryservices/resource-manager/Microsoft.RecoveryServices/RecoveryServices | 5 | 2 | 3 | 3 | 2 | 1 |
| specification/redhatopenshift/resource-manager/Microsoft.RedHatOpenShift/hcpopenshiftclusters | 4 | 1 | 3 | 2 | 1 | 1 |
| specification/storagediscovery/resource-manager/Microsoft.StorageDiscovery/StorageDiscovery | 3 | 0 | 3 | 1 | 0 | 1 |
| specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/WorkbooksApi | 4 | 1 | 3 | 1 | 1 | 0 |
| specification/datadog/resource-manager/Microsoft.Datadog/Datadog | 7 | 4 | 3 | 4 | 4 | 0 |
| specification/iotoperationsmq/resource-manager/Microsoft.IoTOperationsMQ/IoTOperationsMQ | 67 | 69 | -2 | 21 | 58 | -37 |
| specification/azurefleet/resource-manager/Microsoft.AzureFleet/AzureFleet | 10 | 8 | 2 | 2 | 8 | -6 |
| specification/edge/resource-manager/Microsoft.Edge/configurationmanager | 6 | 4 | 2 | 6 | 2 | 4 |
| specification/mysql/resource-manager/Microsoft.DBforMySQL/FlexibleServers | 10 | 8 | 2 | 4 | 8 | -4 |
| specification/redis/resource-manager/Microsoft.Cache/Redis | 3 | 5 | -2 | 1 | 5 | -4 |
| specification/resources/resource-manager/Microsoft.Resources/resources | 7 | 5 | 2 | 6 | 3 | 3 |
| specification/anyscale/resource-manager/Anyscale.Platform/platform | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/azuredependencymap/resource-manager/Microsoft.DependencyMap/DependencyMap | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/databricks/resource-manager/Microsoft.Databricks/Databricks | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/dataprotection/resource-manager/Microsoft.DataProtection/DataProtection | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/developerhub/resource-manager/Microsoft.DevHub/DeveloperHub | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/elastic/resource-manager/Microsoft.Elastic/Elastic | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/ews/resource-manager/Microsoft.SecretSyncController/SecretSyncController | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/extendedlocation/resource-manager/Microsoft.ExtendedLocation/CustomLocations | 3 | 1 | 2 | 3 | 1 | 2 |
| specification/imagebuilder/resource-manager/Microsoft.VirtualMachineImages/ImageBuilder | 1 | 3 | -2 | 1 | 3 | -2 |
| specification/peering/resource-manager/Microsoft.Peering/Peering | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/platformvalidation/resource-manager/Microsoft.PlatformValidation/PlatformValidation | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/powerbidedicated/resource-manager/Microsoft.PowerBIdedicated/PowerBIDedicated | 4 | 2 | 2 | 4 | 2 | 2 |
| specification/powerplatform/resource-manager/Microsoft.PowerPlatform/PowerPlatform | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/privatetrafficmanager/resource-manager/Microsoft.Network/PrivateTrafficManager | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/relay/resource-manager/Microsoft.Relay/Relay | 4 | 2 | 2 | 4 | 2 | 2 |
| specification/reservations/resource-manager/Microsoft.Capacity/Reservations/Reservations | 1 | 3 | -2 | 1 | 3 | -2 |
| specification/sphere/resource-manager/Microsoft.AzureSphere/AzureSphere | 3 | 1 | 2 | 3 | 1 | 2 |
| specification/sqlvirtualmachine/resource-manager/Microsoft.SqlVirtualMachine/SqlVirtualMachine | 2 | 0 | 2 | 2 | 0 | 2 |
| specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/AlertProcessingRules | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/PrometheusRuleGroups | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/app/resource-manager/Microsoft.App/SreAgent | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/dell/resource-manager/Dell.Storage/DellStorage | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/healthdataaiservices/resource-manager/Microsoft.HealthDataAIServices/HealthDataAIServices | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/extensions | 5 | 3 | 2 | 2 | 3 | -1 |
| specification/liftrarize/resource-manager/ArizeAi.ObservabilityEval/ObservabilityEval | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/liftrcommvault/Commvault.ContentStore.Management | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/liftrhyperexecute/resource-manager/LambdaTest.HyperExecute/HyperExecute | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/liftrmongodb/resource-manager/MongoDB.Atlas/MongoDBAtlas | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/liftrpinecone/resource-manager/Pinecone.VectorDb/PineconeVectorDb | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/liftrweightsandbiases/resource-manager/Microsoft.WeightsAndBiases/WeightsAndBiases | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/managedoperations/ManagedOps.Management | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/ActionGroupsApi | 3 | 1 | 2 | 2 | 1 | 1 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/TenantActionGroups | 3 | 1 | 2 | 2 | 1 | 1 |
| specification/napster/Napster.CompanionAPI.Management | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/onlineexperimentation/resource-manager/Microsoft.OnlineExperimentation/OnlineExperimentation | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/orbitalplanetarycomputer/Orbital.Management | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/security/resource-manager/Microsoft.Security/Security/ServiceEntitlementSettingsAPI | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/servicebus/resource-manager/Microsoft.ServiceBus/ServiceBus | 5 | 3 | 2 | 4 | 3 | 1 |
| specification/sovereign/resource-manager/Microsoft.Sovereign/Sovereign | 2 | 0 | 2 | 1 | 0 | 1 |
| specification/storagesync/resource-manager/Microsoft.StorageSync/StorageSync | 5 | 3 | 2 | 4 | 3 | 1 |
| specification/azuredatatransfer/resource-manager/Microsoft.AzureDataTransfer/AzureDataTransfer | 6 | 4 | 2 | 4 | 4 | 0 |
| specification/containerstorage/resource-manager/Microsoft.ContainerStorage/ContainerStorage | 4 | 2 | 2 | 2 | 2 | 0 |
| specification/healthbot/resource-manager/Microsoft.HealthBot/HealthBot | 5 | 3 | 2 | 3 | 3 | 0 |
| specification/management/resource-manager/Microsoft.Management/ManagementGroups | 4 | 2 | 2 | 2 | 2 | 0 |
| specification/purview/resource-manager/Microsoft.Purview/Purview | 5 | 3 | 2 | 3 | 3 | 0 |
| specification/domainservices/resource-manager/Microsoft.AAD/DomainServices | 16 | 17 | -1 | 2 | 17 | -15 |
| specification/containerregistry/resource-manager/Microsoft.ContainerRegistry/Registry | 26 | 25 | 1 | 10 | 24 | -14 |
| specification/paloaltonetworks/resource-manager/PaloAltoNetworks.Cloudngfw/Cloudngfw | 16 | 17 | -1 | 4 | 17 | -13 |
| specification/elasticsan/resource-manager/Microsoft.ElasticSan/ElasticSan | 8 | 9 | -1 | 2 | 9 | -7 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/LogProfilesApi | 6 | 5 | 1 | 2 | 5 | -3 |
| specification/signalr/resource-manager/Microsoft.SignalRService/SignalRService | 13 | 12 | 1 | 8 | 11 | -3 |
| specification/webpubsub/resource-manager/Microsoft.SignalRService/SignalRService | 12 | 11 | 1 | 8 | 10 | -2 |
| specification/alertsmanagement/resource-manager/Microsoft.AlertsManagement/TenantActivityLogAlerts | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/authorization/resource-manager/Microsoft.Authorization/Authorization/RoleManagementAlerts | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/awsconnector/AccessAnalyzerAnalyzer.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/AcmCertificateSummary.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ApiGatewayRestApi.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ApiGatewayStage.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/AppSyncGraphqlApi.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/AutoScalingAutoScalingGroup.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/CloudFormationStack.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/CloudFormationStackSet.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/CloudFrontDistribution.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/CloudTrailTrail.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/CloudWatchAlarm.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/CodeBuildProject.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/CodeBuildSourceCredentialsInfo.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ConfigServiceConfigurationRecorder.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ConfigServiceConfigurationRecorderStatus.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ConfigServiceDeliveryChannel.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/DatabaseMigrationServiceReplicationInstance.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/DaxCluster.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/DynamoDBContinuousBackupsDescription.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/DynamoDBTable.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2AccountAttribute.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2Address.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2FlowLog.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2Image.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2InstanceStatus.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2Ipam.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2KeyPair.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2NetworkAcl.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2NetworkInterface.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2RouteTable.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2SecurityGroup.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2Snapshot.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2Subnet.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2Volume.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2Vpc.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2VPCEndpoint.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Ec2VPCPeeringConnection.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/EcrImageDetail.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/EcrRepository.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/EcsCluster.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/EcsService.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/EcsTaskDefinition.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/EfsFileSystem.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/EfsMountTarget.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/EksNodegroup.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ElasticBeanstalkApplication.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ElasticBeanstalkConfigurationTemplate.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ElasticBeanstalkEnvironment.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ElasticLoadBalancingV2Listener.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ElasticLoadBalancingV2LoadBalancer.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ElasticLoadBalancingV2TargetGroup.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/ElasticLoadBalancingv2TargetHealthDescription.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/EmrCluster.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/GuardDutyDetector.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/IamAccessKeyLastUsed.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/IamAccessKeyMetadata.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/IamGroup.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/IamInstanceProfile.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/IamMFADevice.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/IamPasswordPolicy.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/IamPolicyVersion.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/IamRole.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/IamServerCertificate.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/IamVirtualMFADevice.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/KmsAlias.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/KmsKey.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/LambdaFunction.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/LambdaFunctionCodeLocation.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/LightsailBucket.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/LightsailInstance.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/LogsLogGroup.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/LogsLogStream.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/LogsMetricFilter.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/LogsSubscriptionFilter.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Macie2JobSummary.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/MacieAllowList.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/NetworkFirewallFirewall.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/NetworkFirewallFirewallPolicy.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/NetworkFirewallRuleGroup.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/OpenSearchDomainStatus.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/OrganizationsAccount.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/OrganizationsOrganization.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/RdsDBCluster.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/RdsDBInstance.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/RdsDBSnapshot.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/RdsDBSnapshotAttributesResult.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/RdsEventSubscription.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/RdsExportTask.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/RedshiftCluster.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/RedshiftClusterParameterGroup.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Route53DomainsDomainSummary.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Route53HostedZone.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Route53ResourceRecordSet.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/S3AccessControlPolicy.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/S3AccessPoint.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/S3Bucket.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/S3BucketPolicy.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/S3ControlMultiRegionAccessPointPolicyDocument.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/SageMakerApp.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/SageMakerNotebookInstanceSummary.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/SecretsManagerResourcePolicy.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/SecretsManagerSecret.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/SnsSubscription.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/SnsTopic.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/SqsQueue.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/SsmInstanceInformation.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/SsmParameter.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/SsmResourceComplianceSummaryItem.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/Wafv2LoggingConfiguration.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/awsconnector/WafWebACLSummary.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/cloudhealth/resource-manager/Microsoft.CloudHealth/CloudHealth | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/codesigning/resource-manager/Microsoft.CodeSigning/CodeSigning | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/cognitiveservices/resource-manager/Microsoft.CognitiveServices/CognitiveServices | 11 | 12 | -1 | 9 | 8 | 1 |
| specification/communitytraining/resource-manager/Microsoft.Community/Community | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/compute/resource-manager/Microsoft.Compute/Bulkactions | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/computeschedule/resource-manager/Microsoft.ComputeSchedule/ComputeSchedule | 1 | 2 | -1 | 1 | 2 | -1 |
| specification/confidentialledger/resource-manager/Microsoft.ConfidentialLedger/ConfidentialLedger | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/confluent/resource-manager/Microsoft.Confluent/Confluent | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/containerservice/resource-manager/Microsoft.ContainerService/aimanager | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/containerservice/resource-manager/Microsoft.ContainerService/nodecustomization | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/containerservice/resource-manager/Microsoft.ContainerService/preparedimagespecification | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/contosowidgetmanager/Contoso.Management | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/databasefleetmanager/resource-manager/Microsoft.DatabaseFleetManager/DatabaseFleetManager | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/databasewatcher/resource-manager/Microsoft.DatabaseWatcher/DatabaseWatcher | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/datafactory/resource-manager/Microsoft.DataFactory/DataFactory | 4 | 3 | 1 | 2 | 3 | -1 |
| specification/desktopvirtualization/resource-manager/Microsoft.DesktopVirtualization/DesktopVirtualization | 24 | 25 | -1 | 12 | 11 | 1 |
| specification/deviceprovisioningservices/resource-manager/Microsoft.Devices/DeviceProvisioningServices | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/deviceupdate/resource-manager/Microsoft.DeviceUpdate/DuDeviceRegistry | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/devopsinfrastructure/resource-manager/Microsoft.DevOpsInfrastructure/DevOpsInfrastructure | 3 | 2 | 1 | 3 | 2 | 1 |
| specification/dns/resource-manager/Microsoft.Network/Dns | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/durabletask/resource-manager/Microsoft.DurableTask/DurableTask | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/edge/resource-manager/Microsoft.Edge/configurations | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/edge/resource-manager/Microsoft.Edge/disconnectedOperations | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/frontdoor/resource-manager/Microsoft.Network/FrontDoor | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/gcpconnector/resource-manager/Microsoft.GcpConnector/BigQueryDataset | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/gcpconnector/resource-manager/Microsoft.GcpConnector/CloudFunction | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/gcpconnector/resource-manager/Microsoft.GcpConnector/SQLAdminInstances | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/gcpconnector/resource-manager/Microsoft.GcpConnector/StorageBucket | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/github-network/resource-manager/GitHub.Network/GitHubNetwork | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/hanaonazure/resource-manager/Microsoft.HanaOnAzure/HanaOnAzure | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/hdinsight/resource-manager/Microsoft.HDInsight/HDInsight | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/help/resource-manager/Microsoft.Help/Help | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/hybridaks/resource-manager/Microsoft.HybridContainerService/HybridContainerService | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/iothub/resource-manager/Microsoft.Devices/IoTHub | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/iotoperations/resource-manager/Microsoft.IoTOperations/IoTOperations | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/kubernetesconfiguration/resource-manager/Microsoft.KubernetesConfiguration/privateLinkScopes | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/liftrastronomer/resource-manager/Astronomer.Astro/AstronomerAstro | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/liftrqumulo/resource-manager/Qumulo.Storage/QumuloStorage | 4 | 3 | 1 | 2 | 3 | -1 |
| specification/loadtestservice/resource-manager/Microsoft.LoadTestService/loadtesting | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/logic/resource-manager/Microsoft.Logic/Logic | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/management/resource-manager/Microsoft.Management/ServiceGroups | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/maps/resource-manager/Microsoft.Maps/Maps | 4 | 3 | 1 | 4 | 3 | 1 |
| specification/migrate/resource-manager/Microsoft.Migrate/AssessmentProjects | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/mongocluster/resource-manager/Microsoft.DocumentDB/MongoCluster | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/ActivityLogAlertsApi | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/PrivateLinkScopesApi | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/monitor/resource-manager/Microsoft.Insights/Insights/ScheduledQueryRuleApi | 1 | 2 | -1 | 1 | 2 | -1 |
| specification/monitoringservice/resource-manager/Microsoft.Monitor/Accounts | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/msi/resource-manager/Microsoft.ManagedIdentity/ManagedIdentity | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/portal/resource-manager/Microsoft.Portal/Portal | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/programenrollment/resource-manager/Microsoft.ProgramEnrollment/ProgramEnrollment | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/quantum/resource-manager/Microsoft.Quantum/Quantum | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/quota/resource-manager/Microsoft.Quota/Quota | 3 | 2 | 1 | 3 | 2 | 1 |
| specification/recoveryservicesbackup/resource-manager/Microsoft.RecoveryServices/RecoveryServicesBackup | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/redhatopenshift/resource-manager/Microsoft.RedHatOpenShift/OpenShiftClusters | 2 | 1 | 1 | 2 | 1 | 1 |
| specification/resourceconnector/resource-manager/Microsoft.ResourceConnector/ResourceConnector | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/resourcegraph/resource-manager/Microsoft.ResourceGraph/ResourceGraph/GraphQueryApi | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/security/resource-manager/Microsoft.Security/Security/AutomationsAPI | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/security/resource-manager/Microsoft.Security/Security/PrivateLinksAPI | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/security/resource-manager/Microsoft.Security/Security/ServiceEntitlementsAPI | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/storagemover/resource-manager/Microsoft.StorageMover/StorageMover | 4 | 3 | 1 | 3 | 2 | 1 |
| specification/verifiedid/resource-manager/Microsoft.VerifiedId/VerifiedId | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/widget/resource-manager/Microsoft.Widget/Widget | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/workloads/resource-manager/Microsoft.Workloads/monitors | 1 | 0 | 1 | 1 | 0 | 1 |
| specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/WorkbookTemplatesApi | 3 | 2 | 1 | 2 | 2 | 0 |
| specification/databoxedge/resource-manager/Microsoft.DataBoxEdge/DataBoxEdge | 2 | 1 | 1 | 1 | 1 | 0 |
| specification/eventhub/resource-manager/Microsoft.EventHub/Eventhub | 5 | 4 | 1 | 4 | 4 | 0 |
| specification/fabric/resource-manager/Microsoft.Fabric/Fabric | 4 | 3 | 1 | 3 | 3 | 0 |
| specification/nginx/resource-manager/Nginx.NginxPlus/NginxPlus | 4 | 3 | 1 | 3 | 3 | 0 |
| specification/resources/resource-manager/Microsoft.Authorization/policy | 1 | 2 | -1 | 1 | 1 | 0 |
| specification/applicationinsights/resource-manager/Microsoft.Insights/ApplicationInsights/ComponentAPIs | 3 | 3 | 0 | 1 | 3 | -2 |
| specification/hybridconnectivity/resource-manager/Microsoft.HybridConnectivity/HybridConnectivity | 4 | 4 | 0 | 2 | 4 | -2 |
| specification/standbypool/resource-manager/Microsoft.StandbyPool/StandbyPool | 6 | 6 | 0 | 4 | 6 | -2 |
| specification/storageactions/resource-manager/Microsoft.StorageActions/StorageActions | 4 | 4 | 0 | 2 | 4 | -2 |
| specification/attestation/resource-manager/Microsoft.Attestation/Attestation | 2 | 2 | 0 | 1 | 2 | -1 |
| specification/billingtrust/resource-manager/Microsoft.BillingTrust/BillingTrust | 2 | 2 | 0 | 2 | 1 | 1 |
| specification/maintenance/resource-manager/Microsoft.Maintenance/Maintenance | 4 | 4 | 0 | 4 | 3 | 1 |
| specification/security/resource-manager/Microsoft.Security/Security/IoTSecurityAPI | 3 | 3 | 0 | 2 | 3 | -1 |
| specification/security/resource-manager/Microsoft.Security/Security/LegacySettingsAPI | 2 | 2 | 0 | 1 | 2 | -1 |
| specification/securityinsights/resource-manager/Microsoft.SecurityInsights/SecurityInsights | 2 | 2 | 0 | 1 | 2 | -1 |
| specification/servicelinker/resource-manager/Microsoft.ServiceLinker/ServiceLinker | 6 | 6 | 0 | 4 | 3 | 1 |
| specification/trafficmanager/resource-manager/Microsoft.Network/TrafficManager | 6 | 6 | 0 | 2 | 3 | -1 |
