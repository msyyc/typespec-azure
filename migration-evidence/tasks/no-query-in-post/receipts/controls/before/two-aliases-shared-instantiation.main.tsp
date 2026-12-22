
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
model ExtraParameters { @query mode?: string; }

@post op Submit<Extra extends {}>(...ApiVersionParameter, ...Extra): void;

@route("/providers/Microsoft.Controls/first")
op first is Submit<ExtraParameters>;
@route("/providers/Microsoft.Controls/second")
op second is Submit<ExtraParameters>;
