# -*- coding: utf-8 -*-
"""Unit Tests for ga4gh.htsget.compliance.file_validator module"""

import os

from ga4gh.htsget.compliance.file_validator import FileValidator


def test_load_binary_viewer(monkeypatch):
    """pytest: test load_binary uses the viewer matching the file type"""

    called = []

    class FakePopen(object):
        def readlines(self):
            return []

    def fake_popen(command):
        called.append(command)
        return FakePopen()

    monkeypatch.setattr(os, "popen", fake_popen)

    cases = [
        ("file.vcf.gz", "bcftools view "),
        ("file.vcf", "bcftools view "),
        ("file.bcf", "bcftools view "),
        ("file.bam", "samtools view "),
        ("file.cram", "samtools view "),
    ]

    validator = FileValidator("file", "file", None)
    for fp, expected_command in cases:
        called.clear()
        validator.load_binary(fp)
        assert called == [expected_command + fp]
