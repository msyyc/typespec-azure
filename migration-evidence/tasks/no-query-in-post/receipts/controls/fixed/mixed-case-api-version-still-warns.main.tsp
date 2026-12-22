
import "@typespec/http";
import "@typespec/versioning";
import "@azure-tools/typespec-autorest";
import "@azure-tools/typespec-azure-core";
import "@azure-tools/typespec-azure-resource-manager";
using TypeSpec.Http;
using TypeSpec.Versioning;
using Azure.ResourceManager;

@armProviderNamespace namespace Microsoft.Controls;
@route("/providers/Microsoft.Controls/submit") @post
op submit(@query("API-Version") apiVersion: string): void;
