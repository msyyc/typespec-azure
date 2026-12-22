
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
model Widget is TrackedResource<{}> { ...ResourceNameParameter<Widget>; }
model Request { value: string; }
model Response { result: string; }
model ExtraParameters { @query mode?: string; }
@armResourceOperations interface Widgets {
  submit is ArmResourceActionSync<Widget, Request, Response, Parameters = ExtraParameters>;
}
