# Copyright 2013-2019 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import sys

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *


class OtsdaqArtdaqinterface(CMakePackage):
    """The toolkit currently provides functionality for data transfer,
    event building, event reconstruction and analysis (using the art analysis
    framework), process management, system and process state behavior, control
    messaging, local message logging (status and error messages), DAQ process
    and art module configuration, and the writing of event data to disk in ROOT
    format."""

    homepage = "https://cdcvs.fnal.gov/redmine/projects/artdaq/wiki"
    url = (
        "https://github.com/art-daq/otsdaq-artdaqinterface/archive/refs/tags/v2_06_08.tar.gz"
    )
    git = "https://github.com/art-daq/otsdaq-artdaqinterface.git"

    version("develop", branch="develop", get_full_repo=True, submodules=True)
    version("v1_00_00", commit="939bbeafbbcfa75b71ac3d7e4ee7c13da0f539d9")

    def url_for_version(self, version):
        url = "https://github.com/art-daq/otsdaq-artdaqinterface/archive/refs/tags/{0}.tar.gz"
        return url.format(version)

    variant(
        "cxxstd",
        default="20",
        values=("17", "20"),
        multi=False,
        sticky=True,
        description="Use the specified C++ standard when building.",
    )
    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cetmodules@3.26.00:", type="build")

    # find_package calls in CMakeLists.txt
    depends_on("xdaq")
    depends_on("python")
    depends_on("boost")
    depends_on("otsdaq")
    depends_on("artdaq-core")
    depends_on("artdaq")

    depends_on("otsdaq@v3_00_00:,develop", when="@v3_00_00:,develop")
    depends_on("artdaq-suite")

    #    depends_on("xsd") #for ECLWriter
    depends_on("curl")  # for ECLWriter
    depends_on("py-slack-sdk")  # For ChatSupervisor
    depends_on("cppzmq")

    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
        ]
        if os.path.exists("CMakePresets.cmake"):
            args.extend(["--preset", "default"])
        else:
            self.define("artdaq_core_OLD_STYLE_CONFIG_VARS", True)
        return args

    def setup_run_environment(self, env):
        prefix = self.prefix
        # Ensure we can find WebGUI Data
        env.set("OTSDAQ_UTILITIES_DIR", prefix)
        # Ensure we can find libraries
        env.set("OTSDAQ_UTILITIES_LIB", prefix.lib)

    def setup_dependent_run_environment(self, env, dependent_spec):
        prefix = self.prefix
        # Ensure we can find WebGUI Data
        env.set("OTSDAQ_UTILITIES_DIR", prefix)
        # Ensure we can find libraries
        env.set("OTSDAQ_UTILITIES_LIB", prefix.lib)
