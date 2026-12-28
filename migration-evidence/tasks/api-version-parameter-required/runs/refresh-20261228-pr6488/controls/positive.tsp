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
interface Reads<T> {
  @get read(@path name: string, @header("api-version") apiVersion: string): T;
}
@route("/providers/Microsoft.Refresh/widgets/{name}")
interface Widgets extends Reads<string> {}
