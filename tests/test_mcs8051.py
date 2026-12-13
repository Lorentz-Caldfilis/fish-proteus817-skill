"""Issue #6: typed 8051 pinouts and CDB state saved after simulation."""
import os
from pathlib import Path
import struct
import tempfile
import unittest

from fish_proteus.automation import Circuit, Project, ProteusConfig, UnsupportedFormat
from fish_proteus.design_cli import _endpoint
from fish_proteus._vendor.proteus_auto.component_codec import _entities, _package_pins, _render_component


class PackagePinTests(unittest.TestCase):
    geometry = [
        {"name": "P1.0/T2", "flags": 0x310E03},
        {"name": "$EA$", "flags": 0x0E01},
        {"name": "ALE", "flags": 0x0E02},
        {"name": "VCC", "flags": 7},
    ]
    lines = ["ELEMENTS=1", 'IP "$EA$" = 31', 'OP "ALE" = 30', 'IO "P1.0/T2" = 1',
             "PP (GND) = 20", "PP (VCC) = 40"]

    def test_braced_and_bare_pinouts_follow_symbol_order(self):
        expected = [("P1.0/T2", "1"), ("$EA$", "31"), ("ALE", "30"), ("VCC", "40")]
        for lines in (["{" + line + "}" for line in self.lines], self.lines + ["GATESWAP=FALSE"]):
            self.assertEqual(_package_pins(self.geometry, lines), expected)
        self.assertEqual(_endpoint("U1.P1.0/T2"), ("U1", "P1.0/T2"))
        self.assertEqual(_endpoint(["U1", "P1.0"]), ("U1", "P1.0"))

    def test_legacy_pin_groups_and_hidden_power(self):
        lines = ["{ELEMENTS=1}", '{PIN "B" = *}', '{PIN "A" = 1/2}', "{PP (VSS) = 3}",
                 "{COMMON=A,VSS}", "{PINSWAP=A,B}"]
        self.assertEqual(_package_pins([{"name": "A"}, {"name": "B"}], lines),
                         [("A", "1/2"), ("B", "*")])

    def test_invalid_mappings_are_still_rejected(self):
        for line in ("ELEMENTS=2", "ELEMENTS=1", "GATESWAP=TRUE", "PP (GND) = 8",
                     "PP (OTHER) = 1", 'IP "$EA$" = 9', "PINSWAP=ALE,UNKNOWN", "COMMON=UNKNOWN"):
            with self.subTest(line=line), self.assertRaises(UnsupportedFormat):
                _package_pins(self.geometry, self.lines + [line])
        for line in ('{IP "$EA$" = 31', 'IP "$EA$" = 31}', 'OP "$EA$" = 31',
                     'ZZ "$EA$" = 31', 'IP "X" = 31', 'IP "$EA$" = 31/31', "PP ($EA$) = 31"):
            with self.subTest(line=line), self.assertRaises(UnsupportedFormat):
                _package_pins(self.geometry, self.lines[:1] + [line] + self.lines[2:])
        with self.assertRaises(UnsupportedFormat):
            _package_pins(self.geometry, self.lines[:-1])


class EntityDataTests(unittest.TestCase):
    # Independently constructed v7 ROOT record with an empty sheet title.
    header = struct.pack("<4I", 7, 1, 1, 0) + b"\x04ROOT" + bytes(59)
    bridge = bytes.fromhex("0100000001000000000001000000")

    @staticmethod
    def entity(index, payload, aux=0xFFFFFFFF):
        return (struct.pack("<4I", index, 2, 0, index) + b"\x02U" + str(index).encode()
                + struct.pack("<I", 1) + b"\x01P\x011"
                + struct.pack("<I", len(payload)) + payload + struct.pack("<2I", index, aux))

    def test_length_prefixed_bytes_and_following_entity_roundtrip(self):
        payload = b"\x01\xff\x00\x7f\x80\x12\x34\x56\x78"
        first = self.entity(1, payload, 0)
        table = self.header + struct.pack("<I", 3) + first + self.entity(2, bytes(range(256)) * 2)
        table += self.entity(3, b"") + self.bridge
        records, bridge = _entities(table)
        self.assertEqual(bridge, self.bridge)
        self.assertEqual(records["U1"]["model_data"], payload)
        self.assertEqual(records["U2"]["model_data"], bytes(range(256)) * 2)
        self.assertEqual(records["U3"]["model_data"], b"")
        self.assertEqual(records["U3"]["property_index"], 3)
        template = dict(x=0, y=0, device="TEST", symbol="TEST", package="", properties="",
                        pins=[("P", "1")], text_tails=[bytes(8)] * 4, instance=bytes(29),
                        model_data=payload, entity_auxiliary=0)
        self.assertEqual(_render_component(template, "U1", "TEST", 0, 0, 1)[1], first)

    def test_bad_sizes_headers_and_tail_words_fail_closed(self):
        record = self.entity(1, bytes(9))
        prefix = self.header + struct.pack("<I", 1)
        for offset, value in ((4, 3), (8, 1), (-21, 8), (-21, 10), (-21, 0xFFFFFFFF), (-4, 2)):
            damaged = bytearray(record)
            struct.pack_into("<I", damaged, offset, value)
            with self.subTest(offset=offset, value=value), self.assertRaises(UnsupportedFormat):
                _entities(prefix + damaged + self.bridge)
        for end in range(len(record + self.bridge)):
            with self.subTest(truncated_at=end), self.assertRaises(UnsupportedFormat):
                _entities(prefix + (record + self.bridge)[:end])


@unittest.skipUnless(os.environ.get("FISH_GENERIC_TEST_LOCAL") == "1",
                     "Requires installed Proteus inputs. No GUI is launched.")
class MCS8051FileTests(unittest.TestCase):
    def setUp(self):
        self.config = ProteusConfig.discover()
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)

    def test_import_reopen_add_connect_and_import_from_project(self):
        for name, port in (("AT89C51", "P1.0"), ("AT89C52", "P1.0/T2")):
            with self.subTest(name=name):
                c = Circuit(config=self.config)
                c.import_device(name, library="MCS8051")
                c = Circuit.open(c.save(self.folder / f"{name}-empty.pdsprj"), config=self.config)
                c.add(name, "U1", name, 1000000, 1600000)
                c.import_device("DS18B20", library="MAXIM")
                c.add("DS18B20", "U2", "DS18B20", 6200000, 1600000)
                c.connect("U1." + port, "U2.DQ")
                path = c.save(self.folder / f"{name}.pdsprj")
                opened = Circuit.open(path, config=self.config)
                pins = {p["name"]: p["number"] for p in opened.pins("U1")}
                self.assertEqual(set(pins.values()), {str(n) for n in range(1, 41)})
                self.assertEqual([pins[x] for x in (port, "$EA$", "$PSEN$", "ALE", "GND", "VCC")],
                                 ["1", "31", "29", "30", "20", "40"])
                self.assertIn({("U1", port), ("U2", "DQ")}, [set(net) for net in opened.nets()])
                donor = Circuit(config=self.config)
                donor.import_from_project(path, name)
                self.assertEqual(donor.templates[name]["pins"], opened.templates[name]["pins"])

    def test_existing_data_survives_edit_without_leaking_to_new_instances(self):
        c = Circuit(config=self.config)
        c.import_device("DS18B20", library="MAXIM")
        c.add("DS18B20", "U1", "DS18B20", 0, 0)
        project = Project(c.save(self.folder / "initial.pdsprj"))
        # Insert synthetic bytes at the independently located last entity tail.
        end = project._components["U1"]["cdb_offset"] - 4 - len(EntityDataTests.bridge)
        self.assertEqual(project._cdb[end-12:end], struct.pack("<3I", 0, 1, 0xFFFFFFFF))
        payload = bytes(range(9))
        project._cdb[end-12:end-8] = struct.pack("<I", len(payload)) + payload
        source = project.save(self.folder / "with-data.pdsprj")
        # A plausible payload must not hide a mismatched CDB property link.
        struct.pack_into("<I", project._cdb, end + len(payload) - 8, 2)
        invalid = project.save(self.folder / "wrong-property.pdsprj")
        with self.assertRaisesRegex(UnsupportedFormat, "property indices"):
            Circuit.open(invalid, config=self.config)
        opened = Circuit.open(source, config=self.config)
        self.assertEqual(Project(opened.save(self.folder / "copy.pdsprj"))._cdb, Project(source)._cdb)
        opened.rename("U1", "U3")
        opened.add("DS18B20", "U1", "DS18B20", 3000000, 0)
        result = Circuit.open(opened.save(self.folder / "edited.pdsprj"), config=self.config)
        entities, _ = _entities(result._cdb)
        self.assertEqual(entities["U3"]["model_data"], payload)
        self.assertEqual(entities["U1"]["model_data"], b"")
