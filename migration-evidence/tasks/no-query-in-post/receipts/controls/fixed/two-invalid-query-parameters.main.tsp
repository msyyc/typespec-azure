
import "@typespec/http";
import "@typespec/versioning";
import "@azure-tools/typespec-autorest";
import "@azure-tools/typespec-azure-core";
import "@azure-tools/typespec-azure-resource-manager";
using TypeSpec.Http;
using TypeSpec.Versioning;
using Azure.ResourceManager;

@armProviderNamespace
namespace Microsoft.Controls;
model ExtraParameters { @query mode?: string; @query("$filter") filter?: string; }

@post op Submit<Extra extends {}>(...ApiVersionParameter, ...Extra): void;

@route("/providers/Microsoft.Controls/submit")
op submit is Submit<ExtraParameters>;
