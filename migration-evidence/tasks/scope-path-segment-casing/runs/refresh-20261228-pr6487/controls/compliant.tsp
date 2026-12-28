import "@typespec/http";
import "@typespec/rest";
import "@typespec/versioning";
import "@azure-tools/typespec-azure-core";
import "@azure-tools/typespec-azure-resource-manager";
using TypeSpec.Http;
using TypeSpec.Rest;
using TypeSpec.Versioning;
using Azure.ResourceManager;
@service namespace Microsoft.Refresh;
@get @route("/Subscriptions/{id}")
op Read<T>(@path id: T): void;
@route("/subscriptions/{id}")
op read is Read<string>;
