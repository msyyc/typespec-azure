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
model Widget { name: string; }
interface Writes<T> {
  @put write(@path name: string, @body body: T): { @statusCode _: 200; @body body: T; };
}
@route("/providers/Microsoft.Refresh/widgets/{name}")
interface Widgets extends Writes<Widget> {}
