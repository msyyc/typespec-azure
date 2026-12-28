import "@typespec/http";
import "@typespec/rest";
import "@typespec/versioning";
import "@azure-tools/typespec-azure-core";
import "@azure-tools/typespec-azure-resource-manager";
using TypeSpec.Http;
using TypeSpec.Rest;
using TypeSpec.Versioning;
using Azure.ResourceManager;
@service @versioned(Versions) namespace Microsoft.Refresh;
enum Versions { v1: "v1"; }
@get @route("/items")
op GetItem<T>(): T;
op getItem is GetItem<string>;
