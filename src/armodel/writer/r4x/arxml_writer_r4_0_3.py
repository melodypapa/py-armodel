"""AUTOSAR R4.0.3 writer."""

from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


class ARXMLWriterR4_0_3(BaseARXMLWriterR4x):
    """Writer for AUTOSAR R4.0.3."""

    def writeFMFeatureModel(self, element, feature_model):
        self.notImplemented("Unsupported FMFeatureModel in release <4.0.3>")
