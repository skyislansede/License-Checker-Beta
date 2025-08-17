# License Compatibility Information 
LICENSE_INFO = {
    "MIT": "The MIT License is a permissive free software license originating at the Massachusetts Institute of Technology. It allows users to use, modify, and distribute the software as long as the original license and copyright notice are included.",
    "BSD-3-Clause": "The BSD 3-Clause License, also known as the New BSD License or Modified BSD License, is a permissive open-source license. It allows users to use, modify, and distribute the software with very few restrictions, requiring only the preservation of copyright and license notices.",
    "Apache-2.0": "The Apache License 2.0 is a permissive open-source license that grants users broad rights to use, modify, and distribute the software. It is not a copyleft license, allowing for both open-source and proprietary distribution.",
    "GPL-2.0": "The GNU General Public License (GPL) version 2.0 is a copyleft license, requiring derivative works to be distributed under the same license terms. It grants users the freedom to use, modify, and distribute the software, provided that any modifications or derivative works are also released under the GPL.",
    "LGPL-2.1": "The GNU Lesser General Public License (LGPL) version 2.1 is a modified copyleft license, allowing users to use, modify, and distribute the software under certain conditions. It permits linking with proprietary software without requiring the proprietary software to be open source, but any modifications to the LGPL-licensed code must be made available under the LGPL.",
    "LGPL-3.0": "The GNU Lesser General Public License (LGPL) version 3.0 is a copyleft license, imposing certain restrictions on how software can be used, modified, and distributed. It permits linking with both open-source and proprietary software, but any modifications to the LGPL-licensed code must be made available under the LGPL.",
    "GPL-3.0": "The GNU General Public License (GPL) version 3.0 is a strong copyleft license, requiring derivative works to be distributed under the same license terms. It grants users the freedom to use, modify, and distribute the software, but any modifications or derivative works must also be released under the GPL.",
    "AGPL-3.0": "The Affero General Public License (AGPL) version 3.0 is a strong copyleft license, extending the requirements of the GPL to software accessed over a network. It grants users the freedom to use, modify, and distribute the software, but any modifications or derivative works must also be released under the AGPL, even if the software is accessed over a network.",
    "MPL-2.0": "The Mozilla Public License (MPL) version 2.0 is a weak copyleft license, allowing users to use, modify, and distribute the software with minimal restrictions. It requires any modifications to be made available under the MPL when distributing the software.",
    # Mozilla Public License 2.0
    "EFL": "The Eiffel Forum License (EFL) is a permissive open-source license, allowing users to use, modify, and distribute the software with minimal restrictions. It does not impose copyleft requirements, enabling both open-source and proprietary distribution.",
    # Eiffel License
    "CDDL-1.0": "The Common Development and Distribution License (CDDL) version 1.0 is a weak copyleft license, allowing users to use, modify, and distribute the software with certain restrictions. It requires any modifications to be made available under the CDDL when distributing the software.",
    # Common Development and Distribution License
    "CDDL-1.1": "The Common Development and Distribution License (CDDL) version 1.1 is a weak copyleft license, permitting users to use, modify, and distribute the software with certain conditions. It requires any modifications to be made available under the CDDL when distributing the software.",
    "CDDL-2.0": "The Common Development and Distribution License (CDDL) version 2.0(most recent) is a weak copyleft license, permitting users to use, modify, and distribute the software with certain conditions. It requires any modifications to be made available under the CDDL when distributing the software.",
    "zlib": "The zlib License is a permissive open-source license, allowing users to use, modify, and distribute the software with very few restrictions. It does not impose copyleft requirements, enabling both open-source and proprietary distribution.",
    # zlib/libpng License
    "ISC": "The ISC License is a permissive open-source license, allowing users to use, modify, and distribute the software with very few restrictions. It does not impose copyleft requirements, enabling both open-source and proprietary distribution.",
    # ISC License
    "PostgreSQL": "PostgreSQL uses the PostgreSQL License, a permissive open-source license, allowing users to use, modify, and distribute the software with minimal restrictions. It does not impose copyleft requirements, enabling both open-source and proprietary distribution.",
    # PostgreSQL License
    "FreeBSD": "The FreeBSD/Simplified BSD License is a permissive open-source license that allows users to use, modify, and distribute the software with minimal restrictions. It does not impose copyleft requirements, enabling both open-source and proprietary distribution.",
    # Simplified BSD License
    "CC0-1.0": "The CC0 1.0 Universal (CC0 1.0) Public Domain Dedication is not a license perse, but a tool to waive copyright and related rights in a work to the fullest extent permitted by law. It effectively places the work in the public domain, allowing unrestricted use, modification, and distribution without any restrictions. ",
    # Creative Commons Zero
    "Unlicense": "The Unlicense is a public domain dedication tool that effectively releases software into the public domain, allowing users to use, modify, and distribute the software without any restrictions or requirements. It waives all copyright and related rights to the extent possible under law, providing maximum freedom for users.",
    # The Unlicense
    "WTFPL": "The WTFPL (Do What the Fuck You Want to Public License) is a permissive open-source license that allows users to do whatever they want with the software, with no restrictions. It is an extremely permissive license, essentially placing the software in the public domain and allowing for both open-source and proprietary distribution.",
    # Do What The F*ck You Want To Public License
    "Artistic-2.0": "The Artistic License 2.0 is a permissive open-source license that allows users to use, modify, and distribute the software with minimal restrictions. It is not considered a copyleft license, enabling both open-source and proprietary distribution.",
    # Artistic License 2.0
    "APSL": "The Apple Public Source License (APSL) is an open-source license used primarily by Apple for some of its software projects. It combines both permissive and copyleft elements, allowing for broad use and modification while requiring changes to be shared under certain conditions.",
    "PSF": "The Python Software Foundation License (PSF License) is a permissive open-source license used for Python software. It allows users to freely use, modify, and distribute Python software, with minimal restrictions.",
    "CPL": "The Common Public License (CPL) is an open-source license used primarily by IBM for its software projects. It combines permissive and copyleft elements, allowing users to freely use, modify, and distribute the software under certain conditions.",
    "IBM Public": "The IBM Public License is an open-source license used by IBM for some of its software projects, allowing users to freely use, modify, and distribute the software with minimal restrictions.",
    "IPLA": "The IBM International Program License Agreement (IPLA) is a standard license agreement for IBM software products, detailing terms and conditions for usage, distribution, and support.",
    "Boost": "The Boost Software License is a permissive open-source license, allowing users to use, modify, and distribute the software with minimal restrictions. It does not impose copyleft requirements, enabling both open-source and proprietary distribution.",
    # Boost Software License 1.0
}
# Dictionary containing license information

licenses = {
    "MIT": {
          "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "PostgreSQL", "FreeBSD","CC0-1.0", "CDDL-2.0", "Unlicense", "WTFPL", "Artistic-2.0", "Boost"],
          "potentially_compatible_with_edits": ["EFL", "CDDL-1.0", "CDDL-1.1"],
          "incompatible": ["LGPL-2.1", "LGPL-3.0", "GPL-2.0", "GPL-3.0", "zlib", "ISC"],
          "compatible_comments": {
            "BSD-3-Clause": "Both licenses are permissive and have similar terms regarding usage, modification, and distribution.",
            "Apache-2.0": "Both licenses are permissive and have similar terms regarding usage, modification, and distribution.",
            "CDDL-2.0": "CDDL-2.0 is permissive and allows modification and distribution similar to the MIT License.",
            "PostgreSQL": "The PostgreSQL License (also known as the PostgreSQL License or PostgreSQL Modified BSD License) is a variant of the BSD License. It is compatible with the MIT License.",
            "FreeBSD": "The FreeBSD/Simplified BSD License (also known as the 2-Clause BSD License) is permissive and compatible with the MIT License.",
            "CC0-1.0": "The CC0-1.0 License (Creative Commons Zero) is a public domain dedication tool. It allows for maximum freedom and is compatible with the MIT License.",
            "Unlicense": "The Unlicense is an ultra-permissive license that effectively places the work in the public domain. It is compatible with the MIT License.",
            "WTFPL": "The WTFPL is an extremely permissive license that allows almost any use. It aligns with the MIT License in terms of permissiveness.",
            "Artistic-2.0": "The Artistic-2.0 License is a permissive license used primarily for Perl software. It is compatible with the MIT License.",
            "Boost": "The Boost License is permissive and compatible with the MIT License. It allows for reuse and modification."
        },
        "potentially_compatible_with_edits_comment": {
            "CDDL-1.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the MIT License, such as clarifying the preservation of copyright and license notices.",
            "CDDL-1.1": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the MIT License, such as clarifying the preservation of copyright and license notices.",
            "EFL": "The EFL is permissive but may require some modifications to align with the requirements of the MIT License, particularly regarding the preservation of copyright and license notices.",
        },
        "incompatible_comment": {
            "GPL-2.0": "The GPL licenses are copyleft licenses that impose stricter requirements on derivative works, including making the entire work available under the GPL.",
            "GPL-3.0": "The GPL licenses are copyleft licenses that impose stricter requirements on derivative works, including making the entire work available under the GPL.",
            "LGPL-2.1": "While the LGPL permits linking with proprietary software, it requires any modifications to the LGPL-licensed code to be released under the LGPL, which is more restrictive than the MIT License.",
            "LGPL-3.0": "While the LGPL permits linking with proprietary software, it requires any modifications to the LGPL-licensed code to be released under the LGPL, which is more restrictive than the MIT License.",
            "AGPL-3.0": "The AGPL-3.0 extends the requirements of the GPL to software accessed over a network, imposing additional restrictions on distribution and use compared to the MIT License.",
            "MPL-2.0": "While the MPL-2.0 is a weak copyleft license, it may impose additional requirements on distribution and source code availability compared to the MIT License.",
            "zlib": "While both licenses are permissive, they have different terms and may not align perfectly with the requirements of the MIT License.",
            "ISC": "While the ISC license is permissive, It has different terms and may not align perfectly with the requirements of the MIT License."
        }
    },
    "BSD-3-Clause": {
        "compatible": ["MIT", "Apache-2.0", "CDDL-2.0", "zlib", "ISC"],
        "potentially_compatible_with_edits": ["EFL", "CDDL-1.0", "CDDL-1.1"],
        "incompatible": ["GPL-2.0", "GPL-3.0", "LGPL-2.1", "LGPL-3.0", "AGPL-3.0", "MPL-2.0"],
        "compatible_comments": {
            "MIT": "Both licenses are permissive and have similar terms regarding usage, modification, and distribution.",
            "Apache-2.0": "Both licenses are permissive and have similar terms regarding usage, modification, and distribution.",
            "CDDL-2.0": "CDDL-2.0 is permissive and allows modification and distribution similar to the BSD-3-Clause License.",
            "zlib": "Both licenses are permissive and have minimal restrictions, aligning well with the BSD-3-Clause License.",
            "ISC": "Both licenses are permissive and have minimal restrictions, aligning well with the BSD-3-Clause License."
        },
        "potentially_compatible_with_edits_comment": {
            "EFL": "The EFL is permissive but may require some modifications to align with the requirements of the BSD-3-Clause License, particularly regarding the preservation of copyright and license notices.",
            "CDDL-1.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the BSD-3-Clause License, such as clarifying the preservation of copyright and license notices.",
            "CDDL-1.1": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the BSD-3-Clause License, such as clarifying the preservation of copyright and license notices."
        },
        "incompatible_comment": {
            "GPL-2.0": "The GPL licenses are copyleft licenses that impose stricter requirements on derivative works compared to the BSD-3-Clause License.",
            "GPL-3.0": "The GPL licenses are copyleft licenses that impose stricter requirements on derivative works compared to the BSD-3-Clause License.",
            "LGPL-2.1": "While the LGPL permits linking with proprietary software, it requires any modifications to the LGPL-licensed code to be released under the LGPL, which is more restrictive than the BSD-3-Clause License.",
            "LGPL-3.0": "While the LGPL permits linking with proprietary software, it requires any modifications to the LGPL-licensed code to be released under the LGPL, which is more restrictive than the BSD-3-Clause License.",
            "AGPL-3.0": "The AGPL-3.0 extends the requirements of the GPL to software accessed over a network, imposing additional restrictions on distribution and use compared to the BSD-3-Clause License.",
            "MPL-2.0": "While the MPL-2.0 is a weak copyleft license, it may impose additional requirements on distribution and source code availability compared to the BSD-3-Clause License."
        }
    },
    "Apache-2.0": {
        "compatible": ["Apache-2.0","MIT", "BSD-3-Clause", "CDDL-2.0", "zlib", "ISC"],
        "potentially_compatible_with_edits": ["EFL", "CDDL-1.0", "CDDL-1.1"],
        "incompatible": ["GPL-2.0", "GPL-3.0", "LGPL-2.1", "LGPL-3.0", "AGPL-3.0", "MPL-2.0"],
        "compatible_comment": {
            "MIT": "Both licenses are permissive and have similar terms regarding usage, modification, and distribution.",
            "BSD-3-Clause": "Both licenses are permissive and have similar terms regarding usage, modification, and distribution.",
            "CDDL-2.0": "CDDL-2.0 is permissive and allows modification and distribution similar to the Apache-2.0 License.",
            "zlib": "Both licenses are permissive and have minimal restrictions, aligning well with the Apache-2.0 License.",
            "ISC": "Both licenses are permissive and have minimal restrictions, aligning well with the Apache-2.0 License."
        },
        "potentially_compatible_with_edits_comment": {
            "EFL": "The EFL is permissive but may require some modifications to align with the requirements of the Apache-2.0 License, particularly regarding the preservation of copyright and license notices.",
            "CDDL-1.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the Apache-2.0 License, such as clarifying the preservation of copyright and license notices.",
            "CDDL-1.1": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the Apache-2.0 License, such as clarifying the preservation of copyright and license notices."
        },
        "incompatible_comment": {
            "GPL-2.0": "The GPL licenses are copyleft licenses that impose stricter requirements on derivative works compared to the Apache-2.0 License.",
            "GPL-3.0": "The GPL licenses are copyleft licenses that impose stricter requirements on derivative works compared to the Apache-2.0 License.",
            "LGPL-2.1": "While the LGPL permits linking with proprietary software, it requires any modifications to the LGPL-licensed code to be released under the LGPL, which is more restrictive than the Apache-2.0 License.",
            "LGPL-3.0": "While the LGPL permits linking with proprietary software, it requires any modifications to the LGPL-licensed code to be released under the LGPL, which is more restrictive than the Apache-2.0 License.",
            "AGPL-3.0": "The AGPL-3.0 extends the requirements of the GPL to software accessed over a network, imposing additional restrictions on distribution and use compared to the Apache-2.0 License.",
            "MPL-2.0": "While the MPL-2.0 is a weak copyleft license, it may impose additional requirements on distribution and source code availability compared to the Apache-2.0 License."
        }
        },
    "GPL-2.0": {
        "compatible": ["LGPL-2.1"],
        "potentially_compatible_with_edits": ["LGPL-3.0", "CDDL-2.0"],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "AGPL-3.0", "MPL-2.0", "EFL", "CDDL-1.0", "CDDL-1.1",
                         "zlib", "ISC", "PostgreSQL", "FreeBSD", "CC0-1.0", "Unlicense", "WTFPL",
                         "Artistic-2.0", "APSL", "PSF",
                         "CPL", "IBM Public", "IPLA",
                         "Boost"],
        "compatible_comment": {
            "LGPL-2.1": "The LGPL-2.1 is a modified copyleft license that allows linking with proprietary software without requiring the proprietary software to be open source, aligning well with the GPL-2.0."
        },
        "potentially_compatible_with_edits_comment": {
            "LGPL-3.0": "While the LGPL permits linking with proprietary software, it imposes stricter requirements on derivative works compared to the GPL-2.0. Some adjustments may be necessary to ensure compatibility.",
            "CDDL-2.0": "CDDL-2.0 is a permissive license, but it may require adjustments to ensure compatibility with the GPL-2.0, particularly regarding the preservation of copyright and license notices."
        },
        "incompatible_comment": {
            "MIT": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "BSD-3-Clause": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Apache-2.0": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "AGPL-3.0": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "MPL-2.0": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "EFL": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CDDL-1.0": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CDDL-1.1": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "zlib": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "ISC": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "PostgreSQL": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "FreeBSD": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CC0-1.0": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Unlicense": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "WTFPL": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Artistic-2.0": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "APSL": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "PSF": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CPL": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "IBM": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "IPLA": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Boost": "The GPL-2.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms."
        }
    },
    "LGPL-2.1": {
        "compatible": ["LGPL-3.0"],
        "potentially_compatible_with_edits": ["CDDL-2.0"],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "AGPL-3.0", "MPL-2.0", "EFL", "CDDL-1.0",
                         "CDDL-1.1", "zlib", "ISC", "PostgreSQL", "FreeBSD", "CC0-1.0", "Unlicense",
                         "WTFPL", "Artistic-2.0", "APSL", "PSF",
                         "CPL", "IBM Public", "IPLA",
                         "Boost"],
        "compatible_comment": {
            "LGPL-3.0": "Both versions of the LGPL are similar in terms of permitting linking with proprietary software without requiring the proprietary software to be open source."
        },
        "potentially_compatible_with_edits_comment": {
            "CDDL-2.0": "CDDL-2.0 is a permissive license, but it may require adjustments to ensure compatibility with the LGPL-2.1, particularly regarding the preservation of copyright and license notices."
        },
        "incompatible_comment": {
            "MIT": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "BSD-3-Clause": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Apache-2.0": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "GPL-2.0": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "AGPL-3.0": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "MPL-2.0": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "EFL": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CDDL-1.0": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CDDL-1.1": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "zlib": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "ISC": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "PostgreSQL": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "FreeBSD": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CC0-1.0": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Unlicense": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "WTFPL": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Artistic-2.0": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "APSL": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "PSF": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CPL": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "IBM Public": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "IPLA": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Boost": "The LGPL-2.1 is a modified copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms."
        }
    },
    "LGPL-3.0": {
        "compatible": ["LGPL-2.1"],
        "potentially_compatible_with_edits": ["CDDL-2.0"],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "AGPL-3.0", "MPL-2.0", "EFL", "CDDL-1.0",
                         "CDDL-1.1", "zlib", "ISC", "PostgreSQL", "FreeBSD", "CC0-1.0", "Unlicense",
                         "WTFPL", "Artistic-2.0", "APSL", "PSF",
                         "CPL", "IBM Public", "IPLA",
                         "Boost"],
        "compatible_comment": {
            "LGPL-2.1": "Both versions of the LGPL permit linking with proprietary software without requiring the proprietary software to be open source."
        },
        "potentially_compatible_with_edits_comment": {
            "CDDL-2.0": "CDDL-2.0 is a permissive license, but it may require adjustments to ensure compatibility with the LGPL-3.0, particularly regarding the preservation of copyright and license notices."
        },
        "incompatible_comment": {
            "MIT": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "BSD-3-Clause": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Apache-2.0": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "GPL-2.0": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "AGPL-3.0": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "MPL-2.0": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "EFL": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CDDL-1.0": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CDDL-1.1": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "zlib": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "ISC": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "PostgreSQL": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "FreeBSD": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CC0-1.0": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Unlicense": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "WTFPL": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Artistic-2.0": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "APSL": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "PSF": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CPL": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "IBM Public": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "IPLA": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Boost": "The LGPL-3.0 is a copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms."
        }
    },
    "GPL-3.0": {
        "compatible": ["AGPL-3.0"],
        "potentially_compatible_with_edits": ["LGPL-2.1", "LGPL-3.0", "CDDL-2.0"],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "MPL-2.0", "EFL", "CDDL-1.0", "CDDL-1.1",
                         "zlib", "ISC", "PostgreSQL", "FreeBSD", "CC0-1.0", "Unlicense", "WTFPL",
                         "Artistic-2.0", "APSL", "PSF",
                         "CPL", "IBM Public", "IPLA",
                         "Boost"],
        "compatible_comment": {
            "AGPL-3.0": "Both licenses are strong copyleft licenses, requiring derivative works to be distributed under the same license terms."
        },
        "potentially_compatible_with_edits_comment": {
            "LGPL-2.1": "While the LGPL permits linking with proprietary software, it imposes stricter requirements on derivative works compared to the GPL-3.0. Some adjustments may be necessary to ensure compatibility.",
            "LGPL-3.0": "While the LGPL permits linking with proprietary software, it imposes stricter requirements on derivative works compared to the GPL-3.0. Some adjustments may be necessary to ensure compatibility.",
            "CDDL-2.0": "CDDL-2.0 is a permissive license, but it may require adjustments to ensure compatibility with the GPL-3.0, particularly regarding the preservation of copyright and license notices."
        },
        "incompatible_comment": {
            "MIT": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "BSD-3-Clause": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Apache-2.0": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "GPL-2.0": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "MPL-2.0": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "EFL": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CDDL-1.0": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CDDL-1.1": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "zlib": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "ISC": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "PostgreSQL": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "FreeBSD": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CC0-1.0": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Unlicense": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "WTFPL": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Artistic-2.0": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Apple Public Source License": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "PSF": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "CPL": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "IBM Public": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "IPLA": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms.",
            "Boost": "The GPL-3.0 is a strong copyleft license that imposes restrictions on derivative works, requiring them to be distributed under the same license terms."
        }
    },
    "AGPL-3.0": {
        "compatible": [],
        "potentially_compatible_with_edits": [],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0", "LGPL-2.1", "LGPL-3.0", "MPL-2.0",
                         "EFL", "CDDL-1.0", "CDDL-1.1", "zlib", "ISC", "PostgreSQL", "FreeBSD",
                         "CC0-1.0", "Unlicense", "WTFPL", "Artistic-2.0", "APSL", "PSF",
                         "CPL", "IBM Public", "IPLA", "Boost"],
        "compatible_comment": {},           
        "potentially_compatible_with_edits_comment": {},     
        "incompatible_comment": {}
    },
    "MPL-2.0": {
        "compatible": ["CDDL-2.0"],
        "potentially_compatible_with_edits": [],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "LGPL-2.1", "LGPL-3.0", "GPL-3.0", "AGPL-3.0",
                         "EFL", "CDDL-1.0", "CDDL-1.1", "zlib", "ISC", "PostgreSQL", "FreeBSD",
                         "CC0-1.0", "Unlicense", "WTFPL", "Artistic-2.0", "APSL", "PSF", "CPL",
                         "IBM Public", "IPLA", "Boost"],
        "incompatible_comment": {
            "MIT": "The MPL-2.0 imposes specific requirements on distribution and source code availability that may not align with the permissive terms of the MIT License.",
            "BSD-3-Clause": "The MPL-2.0 imposes specific requirements on distribution and source code availability that may not align with the permissive terms of the BSD-3-Clause License.",
            "Apache-2.0": "The MPL-2.0 imposes specific requirements on distribution and source code availability that may not align with the permissive terms of the Apache-2.0 License.",
        }
    },

    "EFL": {
        "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "CDDL-2.0", "zlib", "ISC",
                       "PostgreSQL", "FreeBSD", "CC0-1.0", "Unlicense",
                       "WTFPL", "Artistic-2.0", "Boost"],
        "potentially_compatible_with_edits": ["LGPL-2.1", "LGPL-3.0", "CDDL-1.0", "CDDL-1.1"],
        "incompatible": ["GPL-2.0", "GPL-3.0"],
        "potentially_compatible_with_edits_comment": {
            "LGPL-2.1": "While the EFL is permissive, it may require some modifications to align with the requirements of the LGPL, particularly regarding the preservation of copyright and license notices.",
            "LGPL-3.0": "While the EFL is permissive, it may require some modifications to align with the requirements of the LGPL, particularly regarding the preservation of copyright and license notices.",
            "CDDL-1.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the EFL, such as clarifying the preservation of copyright and license notices.",
            "CDDL-1.1": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the EFL, such as clarifying the preservation of copyright and license notices."
        },
        "incompatible_comment": {
            "GPL-2.0": "The EFL is permissive and does not impose copyleft requirements, so it may be incompatible with the GPL licenses, which require derivative works to be distributed under the same license terms.",
            "GPL-3.0": "The EFL is permissive and does not impose copyleft requirements, so it may be incompatible with the GPL licenses, which require derivative works to be distributed under the same license terms."
        }
    },
    "CDDL-1.0": {
        "compatible": ["CDDL-1.1"],
        "potentially_compatible_with_edits": ["CDDL-2.0"],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "LGPL-2.1", "LGPL-3.0",
                         "GPL-3.0", "AGPL-3.0", "MPL-2.0", "EFL", "zlib", "ISC", "PostgreSQL",
                         "FreeBSD", "CC0-1.0", "Unlicense", "WTFPL", "Artistic-2.0",
                         "APSL", "PSF", "CPL", "IBM Public", "IPLA", "Boost"],
        "potentially_compatible_with_edits_comment": {
            "CDDL-2.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with CDDL-1.0, such as clarifying the preservation of copyright and license notices."
        },
        "incompatible_comment": {
            "MIT": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the MIT License, especially regarding the preservation of copyright and license notices.",
            "BSD-3-Clause": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the BSD-3-Clause License, especially regarding the preservation of copyright and license notices.",
            "Apache-2.0": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the Apache-2.0 License, especially regarding the preservation of copyright and license notices.",
            "GPL-2.0": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the GPL-2.0 License, especially regarding the preservation of copyright and license notices.",
            "LGPL-2.1": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the LGPL-2.1 License, especially regarding the preservation of copyright and license notices.",
            "LGPL-3.0": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the LGPL-3.0 License, especially regarding the preservation of copyright and license notices.",
            "GPL-3.0": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the GPL-3.0 License, especially regarding the preservation of copyright and license notices.",
            "AGPL-3.0": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the AGPL-3.0 License, especially regarding the preservation of copyright and license notices.",
            "MPL-2.0": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the MPL-2.0 License, especially regarding the preservation of copyright and license notices.",
            "EFL": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the EFL, especially regarding the preservation of copyright and license notices.",
            "zlib": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the zlib License, especially regarding the preservation of copyright and license notices.",
            "ISC": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the ISC License, especially regarding the preservation of copyright and license notices.",
            "PostgreSQL": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the PostgreSQL License, especially regarding the preservation of copyright and license notices.",
            "FreeBSD": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the Simplified BSD License, especially regarding the preservation of copyright and license notices.",
            "CC0-1.0": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the CC0-1.0 License, especially regarding the preservation of copyright and license notices.",
            "Unlicense": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the Unlicense, especially regarding the preservation of copyright and license notices.",
            "WTFPL": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the WTFPL, especially regarding the preservation of copyright and license notices.",
            "Artistic-2.0": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the Artistic-2.0 License, especially regarding the preservation of copyright and license notices.",
            "APSL": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the APSL, especially regarding the preservation of copyright and license notices.",
            "PSF": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the PSF License, especially regarding the preservation of copyright and license notices.",
            "CPL": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the CPL, especially regarding the preservation of copyright and license notices.",
            "IBM Public": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the IBM Public License, especially regarding the preservation of copyright and license notices.",
            "IPLA": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the IPLA, especially regarding the preservation of copyright and license notices.",
            "Boost": "CDDL-1.0 is a weak copyleft license and may not align with the terms of the Boost License, especially regarding the preservation of copyright and license notices."
        }
    },
    "CDDL-1.1": {
        "compatible": ["CDDL-1.0"],
        "potentially_compatible_with_edits": ["CDDL-2.0"],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "LGPL-2.1", "LGPL-3.0",
                         "GPL-3.0", "AGPL-3.0", "MPL-2.0", "EFL", "zlib", "ISC", "PostgreSQL",
                         "FreeBSD", "CC0-1.0", "Unlicense", "WTFPL", "Artistic-2.0",
                         "APSL", "PSF", "CPL", "IBM Public", "IPLA", "Boost"],
        "potentially_compatible_with_edits_comment": {
            "CDDL-2.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with CDDL-1.1, such as clarifying the preservation of copyright and license notices."
        },
        "incompatible_comment": {
            "MIT": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the MIT License, especially regarding the preservation of copyright and license notices.",
            "BSD-3-Clause": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the BSD-3-Clause License, especially regarding the preservation of copyright and license notices.",
            "Apache-2.0": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the Apache-2.0 License, especially regarding the preservation of copyright and license notices.",
            "GPL-2.0": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the GPL-2.0 License, especially regarding the preservation of copyright and license notices.",
            "LGPL-2.1": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the LGPL-2.1 License, especially regarding the preservation of copyright and license notices.",
            "LGPL-3.0": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the LGPL-3.0 License, especially regarding the preservation of copyright and license notices.",
            "GPL-3.0": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the GPL-3.0 License, especially regarding the preservation of copyright and license notices.",
            "AGPL-3.0": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the AGPL-3.0 License, especially regarding the preservation of copyright and license notices.",
            "MPL-2.0": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the MPL-2.0 License, especially regarding the preservation of copyright and license notices.",
            "EFL": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the EFL, especially regarding the preservation of copyright and license notices.",
            "zlib": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the zlib License, especially regarding the preservation of copyright and license notices.",
            "ISC": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the ISC License, especially regarding the preservation of copyright and license notices.",
            "PostgreSQL": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the PostgreSQL License, especially regarding the preservation of copyright and license notices.",
            "FreeBSD": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the Simplified BSD License, especially regarding the preservation of copyright and license notices.",
            "CC0-1.0": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the CC0-1.0 License, especially regarding the preservation of copyright and license notices.",
            "Unlicense": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the Unlicense, especially regarding the preservation of copyright and license notices.",
            "WTFPL": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the WTFPL, especially regarding the preservation of copyright and license notices.",
            "Artistic-2.0": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the Artistic-2.0 License, especially regarding the preservation of copyright and license notices.",
            "APSL": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the APSL, especially regarding the preservation of copyright and license notices.",
            "PSF": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the PSF License, especially regarding the preservation of copyright and license notices.",
            "CPL": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the CPL, especially regarding the preservation of copyright and license notices.",
            "IBM Public": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the IBM Public License, especially regarding the preservation of copyright and license notices.",
            "IPLA": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the IPLA, especially regarding the preservation of copyright and license notices.",
            "Boost": "CDDL-1.1 is a weak copyleft license and may not align with the terms of the Boost License, especially regarding the preservation of copyright and license notices."
        }
    },
    "CDDL-2.0": {
        "compatible": ["CDDL-1.0", "CDDL-1.1"],
        "potentially_compatible_with_edits": [],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "LGPL-2.1", "LGPL-3.0",
                         "GPL-3.0", "AGPL-3.0", "MPL-2.0", "EFL", "zlib", "ISC", "PostgreSQL",
                         "FreeBSD", "CC0-1.0", "Unlicense", "WTFPL", "Artistic-2.0",
                         "APSL", "PSF", "CPL", "IBM Public", "IPLA", "Boost"],
        "potentially_compatible_with_edits_comment": {},
        "incompatible_comment": {
            "MIT": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the MIT License, especially regarding the preservation of copyright and license notices.",
            "BSD-3-Clause": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the BSD-3-Clause License, especially regarding the preservation of copyright and license notices.",
            "Apache-2.0": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the Apache-2.0 License, especially regarding the preservation of copyright and license notices.",
            "GPL-2.0": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the GPL-2.0 License, especially regarding the preservation of copyright and license notices.",
            "LGPL-2.1": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the LGPL-2.1 License, especially regarding the preservation of copyright and license notices.",
            "LGPL-3.0": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the LGPL-3.0 License, especially regarding the preservation of copyright and license notices.",
            "GPL-3.0": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the GPL-3.0 License, especially regarding the preservation of copyright and license notices.",
            "AGPL-3.0": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the AGPL-3.0 License, especially regarding the preservation of copyright and license notices.",
            "MPL-2.0": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the MPL-2.0 License, especially regarding the preservation of copyright and license notices.",
            "EFL": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the EFL, especially regarding the preservation of copyright and license notices.",
            "zlib": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the zlib License, especially regarding the preservation of copyright and license notices.",
            "ISC": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the ISC License, especially regarding the preservation of copyright and license notices.",
            "PostgreSQL": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the PostgreSQL License, especially regarding the preservation of copyright and license notices.",
            "FreeBSD": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the Simplified BSD License, especially regarding the preservation of copyright and license notices.",
            "CC0-1.0": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the CC0-1.0 License, especially regarding the preservation of copyright and license notices.",
            "Unlicense": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the Unlicense, especially regarding the preservation of copyright and license notices.",
            "WTFPL": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the WTFPL, especially regarding the preservation of copyright and license notices.",
            "Artistic-2.0": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the Artistic-2.0 License, especially regarding the preservation of copyright and license notices.",
            "APSL": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the APSL, especially regarding the preservation of copyright and license notices.",
            "PSF": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the PSF License, especially regarding the preservation of copyright and license notices.",
            "CPL": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the CPL, especially regarding the preservation of copyright and license notices.",
            "IBM Public": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the IBM Public License, especially regarding the preservation of copyright and license notices.",
            "IPLA": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the IPLA, especially regarding the preservation of copyright and license notices.",
            "Boost": "CDDL-2.0 is a weak copyleft license and may not align with the terms of the Boost License, especially regarding the preservation of copyright and license notices."
        }
    },
    "zlib": {
        "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "ISC", "PostgreSQL", "FreeBSD", "CC0-1.0",
                       "Unlicense", "WTFPL", "Artistic-2.0", "Boost"],
        "potentially_compatible_with_edits": ["LGPL-2.1", "LGPL-3.0",
                                              "CDDL-1.0", "CDDL-1.1", "CDDL-2.0"],
        "incompatible": ["GPL-2.0", "GPL-3.0", "AGPL-3.0", "MPL-2.0", "EFL"],
        "potentially_compatible_with_edits_comment": {
             "LGPL-2.1": "The zlib License is permissive, but it may require some modifications to align with the requirements of the LGPL, particularly regarding the preservation of copyright and license notices.",
             "LGPL-3.0": "The zlib License is permissive, but it may require some modifications to align with the requirements of the LGPL, particularly regarding the preservation of copyright and license notices.",
             "CDDL-1.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the zlib License, such as clarifying the preservation of copyright and license notices.",
             "CDDL-1.1": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the zlib License, such as clarifying the preservation of copyright and license notices.",
             "CDDL-2.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the zlib License, such as clarifying the preservation of copyright and license notices."
        },
        "incompatible_comment": {
             "GPL-2.0": "The zlib License is permissive and does not impose copyleft requirements, so it may be incompatible with the GPL-2.0 License.",
             "GPL-3.0": "The zlib License is permissive and does not impose copyleft requirements, so it may be incompatible with the GPL-3.0 License.",
             "AGPL-3.0": "The zlib License is permissive and does not impose copyleft requirements, so it may be incompatible with the AGPL-3.0 License.",
             "MPL-2.0": "The zlib License is permissive and does not impose copyleft requirements, so it may be incompatible with the MPL-2.0 License.",
             "EFL": "The zlib License is permissive and does not impose copyleft requirements, so it may be incompatible with the Eiffel Forum License (EFL)."
        }  },
    "ISC": {
            "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "zlib", "PostgreSQL",
                           "FreeBSD", "CC0-1.0", "Unlicense", "WTFPL",
                           "Artistic-2.0", "Boost"],
            "potentially_compatible_with_edits": ["LGPL-2.1", "LGPL-3.0",
                                                  "CDDL-1.0", "CDDL-1.1", "CDDL-2.0"],
            "incompatible": ["GPL-2.0", "GPL-3.0", "AGPL-3.0", "MPL-2.0", "EFL"],
            "potentially_compatible_with_edits_comment": {
                "LGPL-2.1": "The ISC License is permissive, but it may require some modifications to align with the requirements of the LGPL, particularly regarding the preservation of copyright and license notices.",
                "LGPL-3.0": "The ISC License is permissive, but it may require some modifications to align with the requirements of the LGPL, particularly regarding the preservation of copyright and license notices.",
                "CDDL-1.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the ISC License, such as clarifying the preservation of copyright and license notices.",
                "CDDL-1.1": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the ISC License, such as clarifying the preservation of copyright and license notices.",
                "CDDL-2.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the ISC License, such as clarifying the preservation of copyright and license notices."
            },
            "incompatible_comment": {
                "GPL-2.0": "The ISC License is permissive and does not impose copyleft requirements, so it may be incompatible with the GPL-2.0 License.",
                "GPL-3.0": "The ISC License is permissive and does not impose copyleft requirements, so it may be incompatible with the GPL-3.0 License.",
                "AGPL-3.0": "The ISC License is permissive and does not impose copyleft requirements, so it may be incompatible with the AGPL-3.0 License.",
                "MPL-2.0": "The ISC License is permissive and does not impose copyleft requirements, so it may be incompatible with the MPL-2.0 License.",
                "EFL": "The ISC License is permissive and does not impose copyleft requirements, so it may be incompatible with the Eiffel Forum License (EFL)."
            }
        },
    "PostgreSQL": {
            "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "zlib", "ISC",
                           "FreeBSD", "CC0-1.0", "Unlicense", "WTFPL",
                           "Artistic-2.0", "Boost"],
            "potentially_compatible_with_edits": ["LGPL-2.1", "LGPL-3.0",
                                                  "CDDL-1.0", "CDDL-1.1", "CDDL-2.0"],
            "incompatible": ["GPL-2.0", "GPL-3.0", "AGPL-3.0", "MPL-2.0", "EFL"],
            "potentially_compatible_with_edits_comment": {
                "LGPL-2.1": "The PostgreSQL License is permissive, but it may require some modifications to align with the requirements of the LGPL, particularly regarding the preservation of copyright and license notices.",
                "LGPL-3.0": "The PostgreSQL License is permissive, but it may require some modifications to align with the requirements of the LGPL, particularly regarding the preservation of copyright and license notices.",
                "CDDL-1.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the PostgreSQL License, such as clarifying the preservation of copyright and license notices.",
                "CDDL-1.1": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the PostgreSQL License, such as clarifying the preservation of copyright and license notices.",
                "CDDL-2.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the PostgreSQL License, such as clarifying the preservation of copyright and license notices."
            },
            "incompatible_comment": {
                "GPL-2.0": "The PostgreSQL License is permissive and does not impose copyleft requirements, so it may be incompatible with the GPL-2.0 License.",
                "GPL-3.0": "The PostgreSQL License is permissive and does not impose copyleft requirements, so it may be incompatible with the GPL-3.0 License.",
                "AGPL-3.0": "The PostgreSQL License is permissive and does not impose copyleft requirements, so it may be incompatible with the AGPL-3.0 License.",
                "MPL-2.0": "The PostgreSQL License is permissive and does not impose copyleft requirements, so it may be incompatible with the MPL-2.0 License.",
                "EFL": "The PostgreSQL License is permissive and does not impose copyleft requirements, so it may be incompatible with the Eiffel Forum License (EFL)."
            }
        },
    "FreeBSD": {
            "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "zlib", "ISC", "PostgreSQL", "CC0-1.0",
                           "Unlicense", "WTFPL", "Artistic-2.0", "Boost"],
            "potentially_compatible_with_edits": ["LGPL-2.1", "LGPL-3.0", "CDDL-1.0", "CDDL-1.1", "CDDL-2.0"],
            "incompatible": ["GPL-2.0", "GPL-3.0", "AGPL-3.0", "MPL-2.0", "EFL"],
            "potentially_compatible_with_edits_comment": {
                "LGPL-2.1": "The Simplified/Free BSD License is permissive, but it may require some modifications to align with the requirements of the LGPL, particularly regarding the preservation of copyright and license notices.",
                "LGPL-3.0": "The Simplified/Free BSD License is permissive, but it may require some modifications to align with the requirements of the LGPL, particularly regarding the preservation of copyright and license notices.",
                "CDDL-1.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the Simplified BSD License, such as clarifying the preservation of copyright and license notices.",
                "CDDL-1.1": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the Simplified BSD License, such as clarifying the preservation of copyright and license notices.",
                "CDDL-2.0": "While CDDL licenses are permissive, they may require adjustments to ensure compatibility with the Simplified BSD License, such as clarifying the preservation of copyright and license notices."
            },      
            "incompatible_comment": {
                "GPL-2.0": "The Simplified/Free BSD License is permissive and does not impose copyleft requirements, so it may be incompatible with the GPL-2.0 License.",
                "GPL-3.0": "The Simplified/Free BSD License is permissive and does not impose copyleft requirements, so it may be incompatible with the GPL-3.0 License.",
                "AGPL-3.0": "The Simplified/Free BSD License is permissive and does not impose copyleft requirements, so it may be incompatible with the AGPL-3.0 License.",
                "MPL-2.0": "The Simplified/Free BSD License is permissive and does not impose copyleft requirements, so it may be incompatible with the MPL-2.0 License.",
                "EFL": "The Simplified/Free BSD License is permissive and does not impose copyleft requirements, so it may be incompatible with the Eiffel Forum License (EFL)."
            }
        },
        "CC0-1.0": {
        "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0",
                       "AGPL-3.0", "MPL-2.0", "LGPL-2.1", "LGPL-3.0", "EFL",
                       "CDDL-1.0", "CDDL-1.1", "CDDL-2.0", "zlib", "ISC",
                       "PostgreSQL", "FreeBSD",
                       "Unlicense", "WTFPL", "Artistic-2.0", "Boost"],
        "incompatible": [],
        "potentially_compatible_with_edits": [],
        "compatible_comment": {
            "MIT": "The CC0-1.0 public domain dedication is compatible with the permissive MIT License, allowing unrestricted use.",
            "BSD-3-Clause": "The permissive BSD-3-Clause License is compatible with CC0-1.0's public domain dedication.",
            "Apache-2.0": "The Apache-2.0 License's permissive terms are compatible with CC0-1.0, allowing broad use and distribution.",
            "GPL-2.0": "The GPL-2.0's copyleft terms do not conflict with the public domain dedication of CC0-1.0.",
            "GPL-3.0": "Similar to GPL-2.0, GPL-3.0's strong copyleft nature is compatible with CC0-1.0's public domain dedication.",
            "AGPL-3.0": "The AGPL-3.0 extends copyleft to network use, which is compatible with CC0-1.0's public domain dedication.",
            "MPL-2.0": "The MPL-2.0's weak copyleft terms align with CC0-1.0, allowing for unrestricted use.",
            "LGPL-2.1": "The LGPL-2.1 permits linking with proprietary software, compatible with the CC0-1.0 public domain dedication.",
            "LGPL-3.0": "Similar to LGPL-2.1, LGPL-3.0's terms are compatible with CC0-1.0.",
            "EFL": "The Eiffel Forum License (EFL) is permissive and compatible with the public domain dedication of CC0-1.0.",
            "CDDL-1.0": "The weak copyleft CDDL-1.0 is compatible with CC0-1.0's public domain dedication.",
            "CDDL-1.1": "Similar to CDDL-1.0, version 1.1 is compatible with CC0-1.0.",
            "CDDL-2.0": "The updated CDDL-2.0's terms align with CC0-1.0.",
            "zlib": "The zlib License is permissive and compatible with the public domain dedication of CC0-1.0.",
            "ISC": "The ISC License is highly permissive, making it compatible with CC0-1.0.",
            "PostgreSQL": "The PostgreSQL License's permissive nature aligns with CC0-1.0.",
            "FreeBSD": "The FreeBSD License is permissive, similar to CC0-1.0.",
            "Unlicense": "The Unlicense, which places works in the public domain, is naturally compatible with CC0-1.0.",
            "WTFPL": "The extremely permissive WTFPL is compatible with the public domain dedication of CC0-1.0.",
            "Artistic-2.0": "The Artistic-2.0 License's permissive terms align well with CC0-1.0.",
            "Boost": "The Boost License's permissive terms are compatible with CC0-1.0's public domain dedication."
        },
        "incompatible_comment": {},
        "potentially_compatible_with_edits_comment": {}
    },
    "Unlicense": {
        "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0",
                       "AGPL-3.0", "MPL-2.0", "LGPL-2.1", "LGPL-3.0", "EFL",
                       "CDDL-1.0", "CDDL-1.1", "CDDL-2.0", "zlib", "ISC",
                       "PostgreSQL", "FreeBSD",
                       "CC0-1.0", "WTFPL", "Artistic-2.0", "Boost"],
        "incompatible": [],
        "potentially_compatible_with_edits": [],
        "compatible_comment": {
            "MIT": "The Unlicense effectively waives all copyright and related rights in a work to the fullest extent possible under law, placing the work in the public domain and allowing unrestricted use, modification, and distribution without any restrictions. Therefore, it is compatible with the permissive MIT License.",
            "BSD-3-Clause": "The BSD-3-Clause License's permissive terms align well with the Unlicense, allowing unrestricted use, modification, and distribution.",
            "Apache-2.0": "The permissive nature of the Apache-2.0 License is compatible with the Unlicense's public domain dedication.",
            "GPL-2.0": "The GPL-2.0's copyleft terms do not conflict with the Unlicense's public domain dedication, making them compatible.",
            "GPL-3.0": "The GPL-3.0, like GPL-2.0, is compatible with the Unlicense due to its copyleft terms that do not conflict with public domain dedication.",
            "AGPL-3.0": "The AGPL-3.0 extends copyleft to network use, but is compatible with the Unlicense's public domain dedication.",
            "MPL-2.0": "The MPL-2.0's weak copyleft nature aligns with the Unlicense, allowing unrestricted use and modification.",
            "LGPL-2.1": "The LGPL-2.1 permits linking with proprietary software, which is compatible with the Unlicense.",
            "LGPL-3.0": "Similar to LGPL-2.1, LGPL-3.0's terms are compatible with the Unlicense.",
            "EFL": "The Eiffel Forum License (EFL) is permissive, making it compatible with the Unlicense.",
            "CDDL-1.0": "The CDDL-1.0's weak copyleft terms are compatible with the Unlicense.",
            "CDDL-1.1": "Similar to CDDL-1.0, version 1.1 is compatible with the Unlicense.",
            "CDDL-2.0": "The updated CDDL-2.0's terms align with the Unlicense.",
            "zlib": "The zlib License's permissive terms are compatible with the Unlicense.",
            "ISC": "The ISC License, being highly permissive, aligns with the Unlicense.",
            "PostgreSQL": "The PostgreSQL License's permissive nature is compatible with the Unlicense.",
            "FreeBSD": "The FreeBSD License's permissive terms align with the Unlicense.",
            "CC0-1.0": "Both CC0-1.0 and the Unlicense place works in the public domain, making them naturally compatible.",
            "WTFPL": "The WTFPL is extremely permissive, making it compatible with the Unlicense.",
            "Artistic-2.0": "The Artistic-2.0 License's permissive nature aligns with the Unlicense.",
            "Boost": "The Boost License's permissive terms are compatible with the Unlicense."
        },
        "incompatible_comment": {},
        "potentially_compatible_with_edits_comment": {}
    },
    "WTFPL": {
        "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0",
                       "AGPL-3.0", "MPL-2.0", "LGPL-2.1", "LGPL-3.0", "EFL",
                       "CDDL-1.0", "CDDL-1.1", "CDDL-2.0", "zlib", "ISC",
                       "PostgreSQL", "FreeBSD",
                       "CC0-1.0", "Unlicense", "Artistic-2.0", "Boost"],
        "incompatible": [],
        "potentially_compatible_with_edits": [],
        "compatible_comment": {
            "MIT": "The WTFPL's extreme permissiveness aligns well with the MIT License's permissive terms, allowing unrestricted use, modification, and distribution.",
            "BSD-3-Clause": "The BSD-3-Clause License's permissive nature is compatible with the WTFPL, allowing unrestricted use, modification, and distribution.",
            "Apache-2.0": "The Apache-2.0 License's permissive terms are compatible with the WTFPL, which allows unrestricted use.",
            "GPL-2.0": "The GPL-2.0's copyleft terms do not conflict with the WTFPL's permissiveness, making them compatible.",
            "GPL-3.0": "The GPL-3.0, like GPL-2.0, is compatible with the WTFPL due to its copyleft terms that do not conflict with the WTFPL's permissiveness.",
            "AGPL-3.0": "The AGPL-3.0's extended copyleft terms do not conflict with the WTFPL's permissiveness, making them compatible.",
            "MPL-2.0": "The MPL-2.0's weak copyleft nature aligns with the WTFPL, allowing unrestricted use and modification.",
            "LGPL-2.1": "The LGPL-2.1 permits linking with proprietary software, which is compatible with the WTFPL.",
            "LGPL-3.0": "Similar to LGPL-2.1, LGPL-3.0's terms are compatible with the WTFPL.",
            "EFL": "The Eiffel Forum License (EFL) is permissive, making it compatible with the WTFPL.",
            "CDDL-1.0": "The CDDL-1.0's weak copyleft terms are compatible with the WTFPL.",
            "CDDL-1.1": "Similar to CDDL-1.0, version 1.1 is compatible with the WTFPL.",
            "CDDL-2.0": "The updated CDDL-2.0's terms align with the WTFPL.",
            "zlib": "The zlib License's permissive terms are compatible with the WTFPL.",
            "ISC": "The ISC License, being highly permissive, aligns with the WTFPL.",
            "PostgreSQL": "The PostgreSQL License's permissive nature is compatible with the WTFPL.",
            "FreeBSD": "The FreeBSD License's permissive terms align with the WTFPL.",
            "CC0-1.0": "Both CC0-1.0 and the WTFPL place works in the public domain, making them naturally compatible.",
            "Unlicense": "The Unlicense is extremely permissive and aligns well with the WTFPL's no-restrictions approach.",
            "Artistic-2.0": "The Artistic-2.0 License's permissive nature aligns with the WTFPL.",
            "Boost": "The Boost License's permissive terms are compatible with the WTFPL."
        },
        "incompatible_comment": {},
        "potentially_compatible_with_edits_comment": {}
    },
    "Artistic-2.0": {
        "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0",
                       "AGPL-3.0", "MPL-2.0", "LGPL-2.1", "LGPL-3.0", "EFL",
                       "CDDL-1.0", "CDDL-1.1", "CDDL-2.0", "zlib", "ISC",
                       "PostgreSQL", "FreeBSD",
                       "CC0-1.0", "Unlicense", "WTFPL", "Boost"],
        "incompatible": [],
        "potentially_compatible_with_edits": [],
        "compatible_comment": {
            "MIT": "The Artistic-2.0 License's permissive nature aligns well with the MIT License, allowing for broad use and distribution with minimal restrictions.",
            "BSD-3-Clause": "The BSD-3-Clause License's permissive terms are compatible with the Artistic-2.0 License, enabling easy use, modification, and distribution.",
            "Apache-2.0": "The Apache-2.0 License's permissive terms are compatible with the Artistic-2.0 License, allowing for flexible use and distribution.",
            "GPL-2.0": "The GPL-2.0's copyleft nature does not conflict with the Artistic-2.0's permissive terms, making them compatible.",
            "GPL-3.0": "The GPL-3.0, similar to GPL-2.0, is compatible with the Artistic-2.0 License due to its permissive terms.",
            "AGPL-3.0": "The AGPL-3.0's extended copyleft terms do not conflict with the Artistic-2.0's permissive nature, ensuring compatibility.",
            "MPL-2.0": "The MPL-2.0's weak copyleft terms are compatible with the Artistic-2.0 License, allowing for broad use and distribution.",
            "LGPL-2.1": "The LGPL-2.1 permits linking with proprietary software, aligning with the permissive terms of the Artistic-2.0 License.",
            "LGPL-3.0": "The LGPL-3.0's terms, like LGPL-2.1, are compatible with the Artistic-2.0 License.",
            "EFL": "The Eiffel Forum License (EFL) is permissive, making it compatible with the Artistic-2.0 License.",
            "CDDL-1.0": "The CDDL-1.0's weak copyleft terms align with the Artistic-2.0's permissive nature, ensuring compatibility.",
            "CDDL-1.1": "Similar to CDDL-1.0, version 1.1 is compatible with the Artistic-2.0 License.",
            "CDDL-2.0": "The updated CDDL-2.0's terms are compatible with the Artistic-2.0 License.",
            "zlib": "The zlib License's permissive terms align well with the Artistic-2.0 License.",
            "ISC": "The ISC License is highly permissive, making it compatible with the Artistic-2.0 License.",
            "PostgreSQL": "The PostgreSQL License's permissive nature aligns with the Artistic-2.0 License.",
            "FreeBSD": "The FreeBSD License's permissive terms are compatible with the Artistic-2.0 License.",
            "CC0-1.0": "Both CC0-1.0 and the Artistic-2.0 License allow for public domain dedication, making them compatible.",
            "Unlicense": "The Unlicense's extremely permissive nature aligns well with the Artistic-2.0 License.",
            "WTFPL": "The WTFPL is extremely permissive, making it naturally compatible with the Artistic-2.0 License.",
            "Boost": "The Boost License's permissive terms align well with the Artistic-2.0 License."
        },
        "incompatible_comment": {},
        "potentially_compatible_with_edits_comment": {}
    },
    "APSL": {
        "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0",
                       "AGPL-3.0", "MPL-2.0", "LGPL-2.1", "LGPL-3.0", "EFL",
                       "CDDL-1.0", "CDDL-1.1", "CDDL-2.0", "zlib", "ISC",
                       "PostgreSQL", "FreeBSD",
                       "CC0-1.0", "Unlicense", "WTFPL", "Boost"],
        "incompatible": [],
        "potentially_compatible_with_edits": [],
        "compatible_comment": {
            "MIT": "The APSL's combination of permissive and copyleft elements aligns well with the permissive terms of the MIT License.",
            "BSD-3-Clause": "The APSL is compatible with the BSD-3-Clause License as both allow for broad use and modification with certain conditions.",
            "Apache-2.0": "The APSL's terms align with the permissive nature of the Apache-2.0 License.",
            "GPL-2.0": "The APSL's copyleft elements are compatible with the strong copyleft nature of the GPL-2.0.",
            "GPL-3.0": "The APSL is compatible with the GPL-3.0 due to similar copyleft requirements.",
            "AGPL-3.0": "The APSL's copyleft requirements align with the AGPL-3.0's extended copyleft terms.",
            "MPL-2.0": "The APSL's weak copyleft terms are compatible with the MPL-2.0.",
            "LGPL-2.1": "The APSL allows linking with proprietary software, aligning with LGPL-2.1.",
            "LGPL-3.0": "Similar to LGPL-2.1, the LGPL-3.0 is compatible with the APSL.",
            "EFL": "The APSL's permissive elements align well with the permissive Eiffel Forum License (EFL).",
            "CDDL-1.0": "The APSL is compatible with the CDDL-1.0 due to their weak copyleft nature.",
            "CDDL-1.1": "The CDDL-1.1's terms are compatible with the APSL.",
            "CDDL-2.0": "The updated CDDL-2.0's terms align with the APSL.",
            "zlib": "The zlib License's permissive nature is compatible with the APSL.",
            "ISC": "The ISC License's permissive terms align well with the APSL.",
            "PostgreSQL": "The PostgreSQL License's permissive nature is compatible with the APSL.",
            "FreeBSD": "The FreeBSD License's permissive terms align well with the APSL.",
            "CC0-1.0": "Both the CC0-1.0 and APSL allow for broad use and modification.",
            "Unlicense": "The Unlicense's permissive nature aligns with the APSL.",
            "WTFPL": "The WTFPL's extremely permissive terms are compatible with the APSL.",
            "Boost": "The Boost License's permissive terms align with the APSL."
        },
        "incompatible_comment": {},
        "potentially_compatible_with_edits_comment": {}
    },
    "PSF": {
        "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0",
                       "AGPL-3.0", "MPL-2.0", "LGPL-2.1", "LGPL-3.0", "EFL",
                       "CDDL-1.0", "CDDL-1.1", "CDDL-2.0", "zlib", "ISC",
                       "PostgreSQL", "FreeBSD",
                       "CC0-1.0", "Unlicense", "WTFPL", "Boost"],
        "incompatible": [],
        "potentially_compatible_with_edits": [],
        "compatible_comment": {
            "MIT": "The PSF License's permissive terms align well with the permissive nature of the MIT License.",
            "BSD-3-Clause": "The PSF License is compatible with the BSD-3-Clause License as both allow for broad use and modification with minimal restrictions.",
            "Apache-2.0": "The PSF License's terms align with the permissive nature of the Apache-2.0 License.",
            "GPL-2.0": "The PSF License's permissive nature is compatible with the strong copyleft requirements of the GPL-2.0.",
            "GPL-3.0": "The PSF License's permissive terms align with the GPL-3.0's strong copyleft requirements.",
            "AGPL-3.0": "The PSF License's permissive terms are compatible with the AGPL-3.0's extended copyleft terms.",
            "MPL-2.0": "The PSF License's permissive terms align with the MPL-2.0's weak copyleft nature.",
            "LGPL-2.1": "The PSF License's permissive terms allow linking with proprietary software, aligning with LGPL-2.1.",
            "LGPL-3.0": "Similar to LGPL-2.1, the LGPL-3.0 is compatible with the PSF License.",
            "EFL": "The PSF License's permissive terms align well with the permissive Eiffel Forum License (EFL).",
            "CDDL-1.0": "The PSF License's permissive terms align with the weak copyleft nature of the CDDL-1.0.",
            "CDDL-1.1": "The CDDL-1.1's terms are compatible with the PSF License.",
            "CDDL-2.0": "The updated CDDL-2.0's terms align with the PSF License.",
            "zlib": "The zlib License's permissive nature is compatible with the PSF License.",
            "ISC": "The ISC License's permissive terms align well with the PSF License.",
            "PostgreSQL": "The PostgreSQL License's permissive nature is compatible with the PSF License.",
            "FreeBSD": "The FreeBSD License's permissive terms align well with the PSF License.",
            "CC0-1.0": "Both the CC0-1.0 and PSF License allow for broad use and modification.",
            "Unlicense": "The Unlicense's permissive nature aligns with the PSF License.",
            "WTFPL": "The WTFPL's extremely permissive terms are compatible with the PSF License.",
            "Boost": "The Boost License's permissive terms align with the PSF License."
        },
        "incompatible_comment": {},
        "potentially_compatible_with_edits_comment": {}
    },
    "CPL": {
        "compatible": ["IBM Public", "IPLA"],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0",
                         "AGPL-3.0", "MPL-2.0", "LGPL-2.1", "LGPL-3.0", "EFL",
                         "CDDL-1.0", "CDDL-1.1", "CDDL-2.0", "zlib", "ISC",
                         "PostgreSQL", "FreeBSD",
                         "CC0-1.0", "Unlicense", "WTFPL", "Artistic-2.0",
                         "APSL", "Boost"],
        "potentially_compatible_with_edits": [],
        "compatible_comment": {
            "IBM Public": "The CPL is the predecessor to the IBM Public License and is often considered compatible with it.",
            "IPLA": "The IPLA is often considered compatible with its predecessor, the CPL, and the IBM Public License."
        },
        "incompatible_comment": {
            "MIT": "The CPL is a copyleft license that requires modifications to be made available under the same license terms, which may be incompatible with the permissive terms of the MIT License.",
            "BSD-3-Clause": "The CPL's copyleft requirements may conflict with the permissive terms of the BSD-3-Clause License.",
            "Apache-2.0": "The CPL's copyleft requirements may conflict with the permissive terms of the Apache-2.0 License.",
            "GPL-2.0": "The CPL's copyleft terms may conflict with the strong copyleft requirements of the GPL-2.0.",
            "GPL-3.0": "The CPL's copyleft terms may conflict with the strong copyleft requirements of the GPL-3.0.",
            "AGPL-3.0": "The CPL's copyleft terms may conflict with the extended copyleft requirements of the AGPL-3.0.",
            "MPL-2.0": "The CPL's copyleft terms may conflict with the weak copyleft requirements of the MPL-2.0.",
            "LGPL-2.1": "The CPL's copyleft terms may conflict with the LGPL-2.1's terms regarding linking with proprietary software.",
            "LGPL-3.0": "The CPL's copyleft terms may conflict with the LGPL-3.0's terms regarding linking with proprietary software.",
            "EFL": "The CPL's copyleft terms may conflict with the permissive nature of the Eiffel Forum License (EFL).",
            "CDDL-1.0": "The CPL's copyleft terms may conflict with the weak copyleft terms of the CDDL-1.0.",
            "CDDL-1.1": "The CPL's copyleft terms may conflict with the weak copyleft terms of the CDDL-1.1.",
            "CDDL-2.0": "The CPL's copyleft terms may conflict with the weak copyleft terms of the CDDL-2.0.",
            "zlib": "The CPL's copyleft terms may conflict with the permissive terms of the zlib License.",
            "ISC": "The CPL's copyleft terms may conflict with the permissive terms of the ISC License.",
            "PostgreSQL": "The CPL's copyleft terms may conflict with the permissive terms of the PostgreSQL License.",
            "FreeBSD": "The CPL's copyleft terms may conflict with the permissive terms of the FreeBSD License.",
            "CC0-1.0": "The CPL's copyleft terms may conflict with the public domain dedication of the CC0-1.0 License.",
            "Unlicense": "The CPL's copyleft terms may conflict with the public domain dedication of the Unlicense.",
            "WTFPL": "The CPL's copyleft terms may conflict with the extremely permissive terms of the WTFPL.",
            "Artistic-2.0": "The CPL's copyleft terms may conflict with the permissive terms of the Artistic-2.0 License.",
            "APSL": "The CPL's copyleft terms may conflict with the permissive and copyleft elements of the APSL.",
            "Boost": "The CPL's copyleft terms may conflict with the permissive terms of the Boost License."
        },
        "potentially_compatible_with_edits_comment": {}
    },
    "IBM Public": {
        "compatible": ["CPL", "IPLA"],
        "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0",
                         "AGPL-3.0", "MPL-2.0", "LGPL-2.1", "LGPL-3.0", "EFL",
                         "CDDL-1.0", "CDDL-1.1", "CDDL-2.0", "zlib", "ISC",
                         "PostgreSQL", "FreeBSD",
                         "CC0-1.0", "Unlicense", "WTFPL", "Artistic-2.0",
                         "APSL", "Boost"],
        "compatible_comment": {
            "CPL": "The IBM Public License is often considered compatible with its predecessor, the CPL.",
            "IPLA": "The IBM Public License is often considered compatible with the IPLA, as both are used for IBM software projects."
        },
        "incompatible_comment": {
            "MIT": "The IBM Public License is a copyleft license with obligations similar to the CPL, which may lead to incompatibility with the permissive terms of the MIT License.",
            "BSD-3-Clause": "The IBM Public License's copyleft terms may conflict with the permissive nature of the BSD-3-Clause License.",
            "Apache-2.0": "The IBM Public License's copyleft terms may conflict with the permissive nature of the Apache-2.0 License.",
            "GPL-2.0": "The IBM Public License's copyleft terms may conflict with the strong copyleft requirements of the GPL-2.0.",
            "GPL-3.0": "The IBM Public License's copyleft terms may conflict with the strong copyleft requirements of the GPL-3.0.",
            "AGPL-3.0": "The IBM Public License's copyleft terms may conflict with the extended copyleft requirements of the AGPL-3.0.",
            "MPL-2.0": "The IBM Public License's copyleft terms may conflict with the weak copyleft nature of the MPL-2.0.",
            "LGPL-2.1": "The IBM Public License's copyleft terms may conflict with the LGPL-2.1's terms regarding linking with proprietary software.",
            "LGPL-3.0": "The IBM Public License's copyleft terms may conflict with the LGPL-3.0's terms regarding linking with proprietary software.",
            "EFL": "The IBM Public License's copyleft terms may conflict with the permissive nature of the Eiffel Forum License (EFL).",
            "CDDL-1.0": "The IBM Public License's copyleft terms may conflict with the weak copyleft terms of the CDDL-1.0.",
            "CDDL-1.1": "The IBM Public License's copyleft terms may conflict with the weak copyleft terms of the CDDL-1.1.",
            "CDDL-2.0": "The IBM Public License's copyleft terms may conflict with the weak copyleft terms of the CDDL-2.0.",
            "zlib": "The IBM Public License's copyleft terms may conflict with the permissive nature of the zlib License.",
            "ISC": "The IBM Public License's copyleft terms may conflict with the permissive nature of the ISC License.",
            "PostgreSQL": "The IBM Public License's copyleft terms may conflict with the permissive nature of the PostgreSQL License.",
            "FreeBSD": "The IBM Public License's copyleft terms may conflict with the permissive nature of the FreeBSD License.",
            "CC0-1.0": "The IBM Public License's copyleft terms may conflict with the public domain dedication of the CC0-1.0 License.",
            "Unlicense": "The IBM Public License's copyleft terms may conflict with the public domain dedication of the Unlicense.",
            "WTFPL": "The IBM Public License's copyleft terms may conflict with the extremely permissive nature of the WTFPL.",
            "Artistic-2.0": "The IBM Public License's copyleft terms may conflict with the permissive nature of the Artistic-2.0 License.",
            "APSL": "The IBM Public License's copyleft terms may conflict with the permissive and copyleft elements of the APSL.",
            "Boost": "The IBM Public License's copyleft terms may conflict with the permissive nature of the Boost License."
        },
        "potentially_compatible_with_edits": [],
        "potentially_compatible_with_edits_comment": {}
    },
    "IPLA": {
            "compatible": ["CPL", "IPL"],
            "incompatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0",
                             "AGPL-3.0", "MPL-2.0", "LGPL-2.1", "LGPL-3.0", "EFL",
                             "CDDL-1.0", "CDDL-1.1", "CDDL-2.0", "zlib", "ISC",
                             "PostgreSQL", "FreeBSD",
                             "CC0-1.0", "Unlicense", "WTFPL", "Artistic-2.0",
                             "APSL", "Boost"],
            "compatible_comment": {
                "CPL": "The IPLA is compatible with the CPL as it shares similar terms and requirements, facilitating seamless integration between projects licensed under these terms.",
                "IBM Public": "The IPLA is compatible with the IBM Public License as they both originate from IBM and have aligned terms and conditions, allowing for collaborative development and distribution."
        },
             "incompatible_comment": {
               "MIT": "The IPLA has specific terms that may conflict with the permissive nature of the MIT License, making them incompatible.",
               "BSD-3-Clause": "The IPLA's specific requirements and conditions may not align with the more permissive BSD-3-Clause License.",
               "Apache-2.0": "The IPLA has terms that might conflict with the Apache-2.0 License's permissive and detailed conditions regarding patents and contributions.",
               "GPL-2.0": "The copyleft nature of GPL-2.0, which requires derivative works to be distributed under the same license, conflicts with the IPLA.",
               "GPL-3.0": "GPL-3.0's strong copyleft provisions are incompatible with the terms of the IPLA.",
               "AGPL-3.0": "The AGPL-3.0 extends GPL-3.0's requirements to network use, creating incompatibility with the IPLA's terms.",
               "MPL-2.0": "The MPL-2.0 has weak copyleft provisions that may not align with the IPLA's specific terms and conditions.",
               "LGPL-2.1": "The LGPL-2.1's modified copyleft terms may not be compatible with the IPLA.",
               "LGPL-3.0": "The LGPL-3.0 introduces terms that could conflict with the IPLA's conditions, making them incompatible.",
               "EFL": "The permissive nature of the EFL does not align with the specific terms of the IPLA, leading to incompatibility.",
               "CDDL-1.0": "The CDDL-1.0's weak copyleft provisions may conflict with the IPLA's terms.",
               "CDDL-1.1": "Similar to CDDL-1.0, version 1.1's weak copyleft terms are incompatible with the IPLA.",
               "CDDL-2.0": "The CDDL-2.0's updated terms still conflict with the IPLA's specific requirements.",
               "zlib": "The permissive zlib License does not align with the IPLA's specific terms.",
               "ISC": "The permissive nature of the ISC License conflicts with the IPLA's conditions.",
               "PostgreSQL": "The PostgreSQL License's permissiveness does not align with the IPLA's terms.",
               "FreeBSD": "The FreeBSD License is too permissive to align with the specific terms of the IPLA.",
               "CC0-1.0": "The public domain dedication of CC0-1.0 is incompatible with the IPLA's specific conditions.",
               "Unlicense": "The Unlicense places works in the public domain, conflicting with the IPLA's terms.",
               "WTFPL": "The extremely permissive WTFPL is not compatible with the IPLA's specific conditions.",
               "Artistic-2.0": "The Artistic-2.0 License's terms do not align with the specific requirements of the IPLA.",
               "APSL": "The APSL's combination of permissive and copyleft elements conflicts with the IPLA's specific terms.",
               "Boost": "The Boost License's permissiveness does not align with the IPLA's specific conditions."
                 
        },
            "potentially_compatible_with_edits": [],
            "potentially_compatible_with_edits_comment": {}
        },

    "Boost": {
            "compatible": ["MIT", "BSD-3-Clause", "Apache-2.0", "GPL-2.0", "GPL-3.0", "AGPL-3.0", "MPL-2.0", "LGPL-2.1",
                       "LGPL-3.0", "EFL", "CDDL-1.0", "CDDL-1.1", "CDDL-2.0", "zlib", "ISC", "PostgreSQL",
                       "FreeBSD", "CC0-1.0", "Unlicense",
                       "WTFPL", "Artistic-2.0", "APSL", "Boost"],
            "incompatible": [],
            "potentially_compatible_with_edits": [],
            "compatible_comment": {
                "MIT": "The Boost License is permissive and allows for broad use, modification, and distribution, similar to the MIT License.",
                "BSD-3-Clause": "Both Boost and BSD-3-Clause licenses are permissive, enabling seamless integration and usage of code.",
                "Apache-2.0": "The Boost License aligns well with the permissive terms of the Apache-2.0 License, allowing for collaborative development.",
                "GPL-2.0": "While GPL-2.0 is a copyleft license, it allows for linking with permissively licensed code such as Boost.",
                "GPL-3.0": "Similar to GPL-2.0, the copyleft nature of GPL-3.0 permits integration with permissively licensed Boost code.",
                "AGPL-3.0": "The AGPL-3.0's network use provisions do not conflict with the permissive Boost License, enabling compatibility.",
                "MPL-2.0": "The MPL-2.0's weak copyleft terms are compatible with the permissive nature of the Boost License.",
                "LGPL-2.1": "The LGPL-2.1 allows for linking with permissively licensed code like Boost without imposing strong copyleft requirements.",
                "LGPL-3.0": "Similar to LGPL-2.1, LGPL-3.0 permits linking with Boost's permissively licensed code.",
                "EFL": "The permissive nature of the Eiffel Forum License (EFL) aligns well with the terms of the Boost License.",
                "CDDL-1.0": "The CDDL-1.0's weak copyleft terms do not conflict with the permissive Boost License.",
                "CDDL-1.1": "Similar to CDDL-1.0, version 1.1 is compatible with the Boost License.",
                "CDDL-2.0": "The updated CDDL-2.0's terms are aligned with the permissive Boost License.",
                "zlib": "The zlib License is permissive and compatible with Boost's terms.",
                "ISC": "The ISC License is highly permissive, making it compatible with the Boost License.",
                "PostgreSQL": "The PostgreSQL License's permissive nature aligns with the Boost License.",
                "FreeBSD": "The FreeBSD License is permissive, similar to the Boost License.",
                "CC0-1.0": "The CC0-1.0 public domain dedication is compatible with the permissive Boost License.",
                "Unlicense": "The Unlicense, which places works in the public domain, is compatible with the Boost License.",
                "WTFPL": "The extremely permissive WTFPL is compatible with the Boost License.",
                "Artistic-2.0": "The Artistic-2.0 License's permissive terms align well with the Boost License.",
                "APSL": "The APSL's combination of permissive and copyleft elements does not conflict with the Boost License.",
                "Boost": "The Boost License is naturally compatible with itself, allowing for free use, modification, and distribution."
        },
            "incompatible_comment": {},
            "potentially_compatible_with_edits_comment": {}
        }
    }

def license_info():
    for i, license in enumerate(LICENSE_INFO, start=1):
        print(f"{i}. {license}")

def check_license_info():
    if not LICENSE_INFO:
        print("No license information available.")
        return

    license_keys = list(LICENSE_INFO.keys())
    for i, key in enumerate(license_keys, start=1):
        print(f"{i}. {key}")

    choice = int(input("Enter your choice: "))
    if 1 <= choice <= len(license_keys):
        print(LICENSE_INFO[license_keys[choice - 1]])
    else:
        print("Invalid choice.")

def verify_compatibility(license1, license2):
    if license2 in licenses[license1]["compatible"]:
     print(f"{license1} License is compatible with {license2}.")
     print(licenses[license1].get("compatible_comment", {}).get(license2, "Compatibility confirmed based on permissive terms."))
    elif license2 in licenses[license1]["potentially_compatible_with_edits"]:
        print(f"{license1} License may be compatible with {license2} with some edits.")
        print(licenses[license1].get("potentially_compatible_with_edits_comment", {}).get(license2, "Some adjustments may be needed for compatibility."))
    elif license2 in licenses[license1]["incompatible"]:
        print(f"{license1} License is incompatible with {license2}.")
        print(licenses[license1].get("incompatible_comment", {}).get(license2, "The licenses have conflicting terms."))
    else:
        print(f"Compatibility between {license1} and {license2} is unknown.")


def license_checker():
    print("1. Check LICENSE_INFO")
    print("2. Compare licenses")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        check_license_info()
    elif choice == 2:
        license1 = input("Enter the first license: ")
        license2 = input("Enter the second license: ")
        verify_compatibility(license1, license2)

# Call the function
license_checker()

# Example usage


if __name__ == "__main__":
    license_checker()
