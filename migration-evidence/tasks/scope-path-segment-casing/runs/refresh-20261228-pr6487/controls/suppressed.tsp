import "@typespec/http";
import "@typespec/rest";
import "@typespec/versioning";
import "@azure-tools/typespec-azure-core";
import "@azure-tools/typespec-azure-resource-manager";
using TypeSpec.Http;
using TypeSpec.Rest;
using TypeSpec.Versioning;
using Azure.ResourceManager;
@service namespace Microsoft.Refresh;
#suppress "@azure-tools/typespec-azure-resource-manager/scope-path-segment-casing" "capture control"
@get @route("/Subscriptions/{id}")
op read(@path id: string): void;
