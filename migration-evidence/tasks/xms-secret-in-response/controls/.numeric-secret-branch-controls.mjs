export function sameConcreteDeclaration(sourceProperty, sourceModel, selectedProperty, selectedModel) {
  return sourceProperty.source?.astNodeId != null &&
    sourceProperty.source.astNodeId === selectedProperty.source?.astNodeId &&
    sourceProperty.source.fileId === selectedProperty.source?.fileId &&
    sourceModel.source?.astNodeId != null &&
    sourceModel.source.astNodeId === selectedModel.source?.astNodeId &&
    sourceModel.source.fileId === selectedModel.source?.fileId &&
    sourceModel.typeName === selectedModel.typeName &&
    JSON.stringify(sourceModel.template) === JSON.stringify(selectedModel.template);
}

export function sameReadContext(original, sourceOperation, selectedOperation, metadata) {
  return original.project === metadata.project && original.apiVersion === metadata.apiVersion &&
    sourceOperation?.typeId != null && selectedOperation?.sourceType === sourceOperation.typeId &&
    original.role !== "request";
}

export function receiverCompatible(receiver, model, property, modelProperties) {
  const doc = (type) => {
    const explicit = type.decorators?.find((d) => d.name === "@doc");
    return explicit?.args?.[0]?.jsValue ??
      type.decorators?.find((d) => d.name === "docFromCommentDecorator")?.args?.[1]?.jsValue;
  };
  const names = [model.name, ...model.decorators.filter((d) =>
    d.name === "@clientName" && d.args.length === 1).map((d) => d.args[0].jsValue)];
  return names.includes(receiver.name) &&
    property.jsonName === receiver.property &&
    (receiver.schema.description == null || receiver.schema.description === doc(model)) &&
    Object.keys(receiver.schema.properties ?? {}).every((name) => modelProperties.some((p) => p.jsonName === name)) &&
    (receiver.value.description == null || receiver.value.description === doc(property));
}

export function unmarkedReadSecret(property, type, model) {
  return property.secret === false && type.secret === false &&
    model.usage?.output === true && type.builtinName === "string" &&
    property.lifecycle.some((v) => v.name === "Read");
}
