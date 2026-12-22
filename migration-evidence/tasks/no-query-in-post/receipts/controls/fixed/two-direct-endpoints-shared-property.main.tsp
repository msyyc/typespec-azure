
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

@route("/providers/Microsoft.Controls/first") @post
op first(...ApiVersionParameter, ...ExtraParameters): void;
@route("/providers/Microsoft.Controls/second") @post
op second(...ApiVersionParameter, ...ExtraParameters): void;
