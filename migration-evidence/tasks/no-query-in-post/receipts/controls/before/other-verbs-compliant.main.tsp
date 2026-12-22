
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

@route("/providers/Microsoft.Controls/widgets")
interface Widgets {
  @get read(...ApiVersionParameter, ...ExtraParameters): void;
  @put create(...ApiVersionParameter, ...ExtraParameters): void;
  @patch update(...ApiVersionParameter, ...ExtraParameters): void;
  @delete delete(...ApiVersionParameter, ...ExtraParameters): void;
}
