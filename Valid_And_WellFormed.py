from lxml import etree

with open("Schema.xsd", "rb") as f:
    schema = etree.XMLSchema(etree.parse(f))

doc = etree.parse("index.xml")

if schema.validate(doc):
    print("Valid and well-formed XML.")
else:
    for error in schema.error_log:
        print(error.line, error.message)