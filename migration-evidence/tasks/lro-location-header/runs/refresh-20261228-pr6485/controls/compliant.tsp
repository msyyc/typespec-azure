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
@post @route("/providers/Microsoft.Refresh/start")
op Start<T>(): { @statusCode _: 202; @header("Location") location: string; };
op start is Start<string>;
