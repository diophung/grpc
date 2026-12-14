"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import xml.etree.ElementTree as ET
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def packages(path, name):
    root = ET.parse(ROOT / path)
    return [entry.get("version") or entry.get("Version") for entry in root.iter()
            if (entry.get("id") or entry.get("Include")) == name]


def references(path, package):
    project = ET.parse(ROOT / path)
    pattern = rf"[\\/]packages[\\/]{re.escape(package)}\.(\d+(?:\.\d+)+)[\\/]"
    return [match[1] for entry in project.findall(".//{*}HintPath")
            if (match := re.search(pattern, entry.text, re.IGNORECASE))]


class DependencySecurity(unittest.TestCase):
    def test_routeguide_google_protobuf(self):
        values = packages("examples/csharp/RouteGuide/RouteGuide/RouteGuide.csproj", "Google.Protobuf")
        self.assertTrue(values, "Missing RouteGuide Google.Protobuf")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.15.0"))

    def test_routeguide_newtonsoft_json(self):
        values = packages("examples/csharp/RouteGuide/RouteGuide/RouteGuide.csproj", "Newtonsoft.Json")
        self.assertTrue(values, "Missing RouteGuide Newtonsoft.Json")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_droid_google_protobuf(self):
        values = packages("examples/csharp/HelloworldXamarin/Droid/packages.config", "Google.Protobuf")
        self.assertTrue(values, "Missing Droid Google.Protobuf")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.15.0"))

    def test_droid_google_protobuf_reference(self):
        values = references("examples/csharp/HelloworldXamarin/Droid/HelloworldXamarin.Droid.csproj", "Google.Protobuf")
        self.assertTrue(values, "Missing Droid Google.Protobuf reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.15.0"))

    def test_ios_google_protobuf(self):
        values = packages("examples/csharp/HelloworldXamarin/iOS/packages.config", "Google.Protobuf")
        self.assertTrue(values, "Missing iOS Google.Protobuf")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.15.0"))

    def test_ios_system_text_regularexpressions(self):
        values = packages("examples/csharp/HelloworldXamarin/iOS/packages.config", "System.Text.RegularExpressions")
        self.assertTrue(values, "Missing iOS System.Text.RegularExpressions")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.3.1"))

    def test_ios_system_net_http(self):
        values = packages("examples/csharp/HelloworldXamarin/iOS/packages.config", "System.Net.Http")
        self.assertTrue(values, "Missing iOS System.Net.Http")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.3.4"))

    def test_ios_google_protobuf_reference(self):
        values = references("examples/csharp/HelloworldXamarin/iOS/HelloworldXamarin.iOS.csproj", "Google.Protobuf")
        self.assertTrue(values, "Missing iOS Google.Protobuf reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.15.0"))

    def test_grpc_core_tests_newtonsoft_json(self):
        values = packages("src/csharp/Grpc.Core.Tests/Grpc.Core.Tests.csproj", "Newtonsoft.Json")
        self.assertTrue(values, "Missing Grpc.Core.Tests Newtonsoft.Json")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_distribtest_newtonsoft_json(self):
        values = packages("test/distrib/csharp/DistribTest/packages.config", "Newtonsoft.Json")
        self.assertTrue(values, "Missing DistribTest Newtonsoft.Json")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_distribtest_bouncycastle(self):
        values = packages("test/distrib/csharp/DistribTest/packages.config", "BouncyCastle")
        self.assertTrue(values, "Missing DistribTest BouncyCastle")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.8.9"))

    def test_distribtest_newtonsoft_json_reference(self):
        values = references("test/distrib/csharp/DistribTest/DistribTest.csproj", "Newtonsoft.Json")
        self.assertTrue(values, "Missing DistribTest Newtonsoft.Json reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_distribtest_bouncycastle_reference(self):
        values = references("test/distrib/csharp/DistribTest/DistribTest.csproj", "BouncyCastle")
        self.assertTrue(values, "Missing DistribTest BouncyCastle reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.8.9"))


if __name__ == "__main__":
    unittest.main()
