import "@typespec/http";
import "@typespec/rest";
import "@typespec/versioning";
import "@azure-tools/typespec-azure-core";
import "@azure-tools/typespec-azure-resource-manager";
using TypeSpec.Http;
using TypeSpec.Rest;
using TypeSpec.Versioning;
using Azure.ResourceManager;
@armProviderNamespace namespace Microsoft.Refresh;
model Payload { value: string; }
@post @route("/providers/Microsoft.Refresh/upload")
op Upload<T>(@body body: T): void;
op upload is Upload<Payload>;
