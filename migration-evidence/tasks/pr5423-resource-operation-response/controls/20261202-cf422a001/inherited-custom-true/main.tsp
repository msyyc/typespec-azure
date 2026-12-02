
import "@typespec/http";
import "@typespec/rest";
import "@typespec/openapi";
import "@azure-tools/typespec-azure-core";
import "@azure-tools/typespec-azure-resource-manager";
using TypeSpec.Http;
using TypeSpec.Rest;
using TypeSpec.OpenAPI;
using Azure.ResourceManager;
@service @armProviderNamespace namespace Microsoft.Coverage;
model Widget is ProxyResource<{}> { ...ResourceNameParameter<Widget>; }
model Other is ProxyResource<{}> { ...ResourceNameParameter<Other>; }
model Input { value?: string; }
model Lookalike { ...Widget; }
model Base is Azure.ResourceManager.Legacy.CustomAzureResource<true> { value?: string; } model Intermediate extends Base { middle?: string; } @Azure.ResourceManager.Legacy.customAzureResource(#{ isAzureResource: false }) model Child extends Intermediate { extra?: string; }
interface Custom {
  
  @put @route("/providers/Microsoft.Coverage/custom/{customName}")
  replace(@path customName: string, @body body: Input): ArmResponse<Child>;
}
