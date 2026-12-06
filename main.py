import ast
from pathlib import Path


# ============================================================
# [설정] 파일 및 입력 설정
# ============================================================

project_dir = Path(__file__).parent
source_file = project_dir / "examples" / "test_basic.s"
output_file = project_dir / "output" / "test_basic.bin"
lst_output_file = project_dir / "output" / "test_basic.lst"

listing_lines = []

with open(source_file, "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()


# ============================================================
# [명령어] 명령어 정보
# ============================================================

INSTRUCTIONS = {
    # I-type
    "addi": {"operands": 3, "type": "I"},
    "jalr": {"operands": 3, "type": "I"},
    "slti": {"operands": 3, "type": "I"},
    "sltiu": {"operands": 3, "type": "I"},
    "xori": {"operands": 3, "type": "I"},
    "ori": {"operands": 3, "type": "I"},
    "andi": {"operands": 3, "type": "I"},
    "slli": {"operands": 3, "type": "I"},
    "srli": {"operands": 3, "type": "I"},
    "srai": {"operands": 3, "type": "I"},

    # R-type
    "add": {"operands": 3, "type": "R"},
    "sub": {"operands": 3, "type": "R"},
    "sll": {"operands": 3, "type": "R"},
    "slt": {"operands": 3, "type": "R"},
    "sltu": {"operands": 3, "type": "R"},
    "xor": {"operands": 3, "type": "R"},
    "srl": {"operands": 3, "type": "R"},
    "sra": {"operands": 3, "type": "R"},
    "or": {"operands": 3, "type": "R"},
    "and": {"operands": 3, "type": "R"},

    # B-type
    "beq": {"operands": 3, "type": "B"},
    "bne": {"operands": 3, "type": "B"},
    "blt": {"operands": 3, "type": "B"},
    "bge": {"operands": 3, "type": "B"},
    "bltu": {"operands": 3, "type": "B"},
    "bgeu": {"operands": 3, "type": "B"},

    # U-type
    "lui": {"operands": 2, "type": "U"},
    "auipc": {"operands": 2, "type": "U"},

    # J-type
    "jal": {"operands": 2, "type": "J"},

    # Load-type
    "lb": {"operands": 2, "type": "LOAD"},
    "lh": {"operands": 2, "type": "LOAD"},
    "lw": {"operands": 2, "type": "LOAD"},
    "lbu": {"operands": 2, "type": "LOAD"},
    "lhu": {"operands": 2, "type": "LOAD"},

    # Store-type
    "sb": {"operands": 2, "type": "STORE"},
    "sh": {"operands": 2, "type": "STORE"},
    "sw": {"operands": 2, "type": "STORE"},

    # M-type
    "mul": {"operands": 3, "type": "M"},
    "mulh": {"operands": 3, "type": "M"},
    "mulhsu": {"operands": 3, "type": "M"},
    "mulhu": {"operands": 3, "type": "M"},
    "div": {"operands": 3, "type": "M"},
    "divu": {"operands": 3, "type": "M"},
    "rem": {"operands": 3, "type": "M"},
    "remu": {"operands": 3, "type": "M"},

    # CSR-type
    "csrrw": {"operands": 3, "type": "CSR"},
    "csrrs": {"operands": 3, "type": "CSR"},
    "csrrc": {"operands": 3, "type": "CSR"},
    "csrrwi": {"operands": 3, "type": "CSR"},
    "csrrsi": {"operands": 3, "type": "CSR"},
    "csrrci": {"operands": 3, "type": "CSR"},

    # SYSTEM
    "ecall": {"operands": 0, "type": "SYSTEM"},
    "ebreak": {"operands": 0, "type": "SYSTEM"},
    "mret": {"operands": 0, "type": "SYSTEM"},
    "wfi": {"operands": 0, "type": "SYSTEM"},

    "fence": {"operands": 2, "type": "FENCE"},
    "fence.i": {"operands": 0, "type": "FENCE"},

    # PSEUDO
    "nop": {"operands": 0, "type": "PSEUDO"},
    "mv": {"operands": 2, "type": "PSEUDO"},
    "li": {"operands": 2, "type": "PSEUDO"},
    "not": {"operands": 2, "type": "PSEUDO"},
    "neg": {"operands": 2, "type": "PSEUDO"},
    "seqz": {"operands": 2, "type": "PSEUDO"},
    "snez": {"operands": 2, "type": "PSEUDO"},
    "sgtz": {"operands": 2, "type": "PSEUDO"},
    "sltz": {"operands": 2, "type": "PSEUDO"},
    "j": {"operands": 1, "type": "PSEUDO"},
    "jr": {"operands": 1, "type": "PSEUDO"},
    "ret": {"operands": 0, "type": "PSEUDO"},
    "beqz": {"operands": 2, "type": "PSEUDO"},
    "bnez": {"operands": 2, "type": "PSEUDO"},
    "blez": {"operands": 2, "type": "PSEUDO"},
    "bgez": {"operands": 2, "type": "PSEUDO"},
    "bltz": {"operands": 2, "type": "PSEUDO"},
    "bgtz": {"operands": 2, "type": "PSEUDO"},
    "bgt": {"operands": 3, "type": "PSEUDO"},
    "ble": {"operands": 3, "type": "PSEUDO"},
    "bgtu": {"operands": 3, "type": "PSEUDO"},
    "bleu": {"operands": 3, "type": "PSEUDO"},
    "la": {"operands": 2, "type": "PSEUDO"},
    "lla": {"operands": 2, "type": "PSEUDO"},
    "call": {"operands": 1, "type": "PSEUDO"},
    "csrr": {"operands": 2, "type": "PSEUDO"},
    "csrw": {"operands": 2, "type": "PSEUDO"},
    "csrsi": {"operands": 2, "type": "PSEUDO"},
    "csrci": {"operands": 2, "type": "PSEUDO"},
    "csrs": {"operands": 2, "type": "PSEUDO"},
}

print("\n========== 지원 명령어 목록 ==========")

for mnemonic in sorted(INSTRUCTIONS):
    print(mnemonic)

print(f"\n등록된 명령어 수: {len(INSTRUCTIONS)}")
print("======================================\n")

supported_instructions = set(INSTRUCTIONS)

instruction_operand_counts = {
    name: info["operands"]
    for name, info in INSTRUCTIONS.items()
}


# ============================================================
# [명령어] 명령어 상수
# ============================================================

BRANCH_FUNCT3 = {
    "beq": 0b000,
    "bne": 0b001,
    "blt": 0b100,
    "bge": 0b101,
    "bltu": 0b110,
    "bgeu": 0b111
}

OPCODE_I = 0b0010011

I_TYPE_FUNCT3 = {
    "addi": 0b000,
    "slti": 0b010,
    "sltiu": 0b011,
    "xori": 0b100,
    "ori": 0b110,
    "andi": 0b111,
    "slli": 0b001,
    "srli": 0b101,
    "srai": 0b101
}

I_TYPE_FUNCT7 = {
    "srai": 0b0100000
}

OPCODE_JALR = 0b1100111
FUNCT3_JALR = 0b000

OPCODE_R = 0b0110011

R_TYPE_FUNCT3 = {
    "add": 0b000,
    "sub": 0b000,
    "sll": 0b001,
    "slt": 0b010,
    "sltu": 0b011,
    "xor": 0b100,
    "srl": 0b101,
    "sra": 0b101,
    "or": 0b110,
    "and": 0b111
}

R_TYPE_FUNCT7 = {
    "add": 0b0000000,
    "sub": 0b0100000,
    "sra": 0b0100000
}

OPCODE_BRANCH = 0b1100011

OPCODE_LUI = 0b0110111
OPCODE_AUIPC = 0b0010111

OPCODE_JAL = 0b1101111

OPCODE_LOAD = 0b0000011
OPCODE_STORE = 0b0100011

LOAD_FUNCT3 = {
    "lb": 0b000,
    "lh": 0b001,
    "lw": 0b010,
    "lbu": 0b100,
    "lhu": 0b101
}

STORE_FUNCT3 = {
    "sb": 0b000,
    "sh": 0b001,
    "sw": 0b010
}

OPCODE_M = 0b0110011

M_TYPE_FUNCT3 = {
    "mul": 0b000,
    "mulh": 0b001,
    "mulhsu": 0b010,
    "mulhu": 0b011,
    "div": 0b100,
    "divu": 0b101,
    "rem": 0b110,
    "remu": 0b111
}

M_TYPE_FUNCT7 = 0b0000001

OPCODE_CSR = 0b1110011

CSR_FUNCT3 = {
    "csrrw": 0b001,
    "csrrs": 0b010,
    "csrrc": 0b011,
    "csrrwi": 0b101,
    "csrrsi": 0b110,
    "csrrci": 0b111
}

ECALL_CODE = 0x00000073
EBREAK_CODE = 0x00100073
MRET_CODE = 0x30200073
WFI_CODE = 0x10500073

OPCODE_FENCE = 0b0001111
FENCE_I_CODE = 0x0000100F


# ============================================================
# [레지스터] 레지스터 정보
# ============================================================

register_alias_numbers = {
    "zero": 0, "ra": 1, "sp": 2, "gp": 3,
    "tp": 4, "t0": 5, "t1": 6, "t2": 7,
    "s0": 8, "s1": 9, "a0": 10, "a1": 11,
    "a2": 12, "a3": 13, "a4": 14, "a5": 15,
    "a6": 16, "a7": 17, "s2": 18, "s3": 19,
    "s4": 20, "s5": 21, "s6": 22, "s7": 23,
    "s8": 24, "s9": 25, "s10": 26, "s11": 27,
    "t3": 28, "t4": 29, "t5": 30, "t6": 31
}

register_numbers = {
    f"x{i}": i for i in range(32)
}


def get_register_number(name):
    if name in register_numbers:
        return register_numbers[name]

    if name in register_alias_numbers:
        return register_alias_numbers[name]

    return None


CSR_REGISTERS = {
    "mstatus": 0x300,
    "misa": 0x301,
    "medeleg": 0x302,
    "mideleg": 0x303,
    "mie": 0x304,
    "mtvec": 0x305,
    "mscratch": 0x340,
    "mepc": 0x341,
    "mcause": 0x342,
    "mtval": 0x343,
    "mip": 0x344,
    "cycle": 0xC00,
    "time": 0xC01,
    "instret": 0xC02,
    "mhartid": 0xF14
}


# ============================================================
# [주소] 주소 및 기계어 변수
# ============================================================

TEXT_START = 0x00010000

symbol_table = {}

text_location_counter = TEXT_START
data_location_counter = 0
bss_location_counter = 0

machine_code_list = []
data_code_list = []


# ============================================================
# [인코딩] 인코딩 함수
# ============================================================

def encode_i_type(mnemonic, rd_number, rs1_number, immediate):
    funct3 = I_TYPE_FUNCT3[mnemonic]

    if mnemonic in {"slli", "srli", "srai"}:
        funct7 = I_TYPE_FUNCT7.get(mnemonic, 0)
        immediate_field = (funct7 << 5) | (immediate & 0x1F)
    else:
        immediate_field = immediate & 0xFFF

    machine_code = (
        (immediate_field << 20)
        | (rs1_number << 15)
        | (funct3 << 12)
        | (rd_number << 7)
        | OPCODE_I
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def encode_r_type(mnemonic, rd_number, rs1_number, rs2_number):
    funct7 = R_TYPE_FUNCT7.get(mnemonic, 0)
    funct3 = R_TYPE_FUNCT3[mnemonic]

    machine_code = (
        (funct7 << 25)
        | (rs2_number << 20)
        | (rs1_number << 15)
        | (funct3 << 12)
        | (rd_number << 7)
        | OPCODE_R
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def encode_branch(mnemonic, rs1_number, rs2_number, offset):
    immediate = offset & 0x1FFF

    bit_12 = (immediate >> 12) & 1
    bit_10_5 = (immediate >> 5) & 0x3F
    bit_4_1 = (immediate >> 1) & 0xF
    bit_11 = (immediate >> 11) & 1

    machine_code = (
        (bit_12 << 31)
        | (bit_10_5 << 25)
        | (rs2_number << 20)
        | (rs1_number << 15)
        | (BRANCH_FUNCT3[mnemonic] << 12)
        | (bit_4_1 << 8)
        | (bit_11 << 7)
        | OPCODE_BRANCH
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def encode_load(mnemonic, rd_number, rs1_number, immediate):
    machine_code = (
        ((immediate & 0xFFF) << 20)
        | (rs1_number << 15)
        | (LOAD_FUNCT3[mnemonic] << 12)
        | (rd_number << 7)
        | OPCODE_LOAD
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def encode_store(mnemonic, rs1_number, rs2_number, immediate):
    immediate &= 0xFFF

    imm_11_5 = (immediate >> 5) & 0x7F
    imm_4_0 = immediate & 0x1F

    machine_code = (
        (imm_11_5 << 25)
        | (rs2_number << 20)
        | (rs1_number << 15)
        | (STORE_FUNCT3[mnemonic] << 12)
        | (imm_4_0 << 7)
        | OPCODE_STORE
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def encode_system(mnemonic):
    if mnemonic == "ecall":
        return ECALL_CODE.to_bytes(4, "little")
    elif mnemonic == "ebreak":
        return EBREAK_CODE.to_bytes(4, "little")
    elif mnemonic == "mret":
        return MRET_CODE.to_bytes(4, "little")
    elif mnemonic == "wfi":
        return WFI_CODE.to_bytes(4, "little")

    raise ValueError(f"지원하지 않는 SYSTEM 명령어: {mnemonic}")


def encode_jal(rd_number, offset):
    immediate = offset & 0x1FFFFF

    bit_20 = (immediate >> 20) & 1
    bit_10_1 = (immediate >> 1) & 0x3FF
    bit_11 = (immediate >> 11) & 1
    bit_19_12 = (immediate >> 12) & 0xFF

    machine_code = (
        (bit_20 << 31)
        | (bit_10_1 << 21)
        | (bit_11 << 20)
        | (bit_19_12 << 12)
        | (rd_number << 7)
        | OPCODE_JAL
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def encode_jalr(rd_number, rs1_number, immediate):
    machine_code = (
        ((immediate & 0xFFF) << 20)
        | (rs1_number << 15)
        | (FUNCT3_JALR << 12)
        | (rd_number << 7)
        | OPCODE_JALR
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def encode_lui(rd_number, immediate):
    machine_code = (
        ((immediate & 0xFFFFF) << 12)
        | (rd_number << 7)
        | OPCODE_LUI
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def encode_auipc(rd_number, immediate):
    machine_code = (
        ((immediate & 0xFFFFF) << 12)
        | (rd_number << 7)
        | OPCODE_AUIPC
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def parse_memory_operand(operand):
    operand = operand.replace(" ", "")

    if "(" not in operand or not operand.endswith(")"):
        raise ValueError(f"잘못된 메모리 피연산자: {operand}")

    immediate_text, register_text = operand.split("(", 1)
    register_text = register_text[:-1]

    immediate = (
        0 if not immediate_text
        else parse_immediate_value(immediate_text)
    )

    if not -2048 <= immediate <= 2047:
        raise ValueError(f"메모리 즉시값 범위 초과: {immediate}")

    register_number = get_register_number(register_text)

    if register_number is None:
        raise ValueError(f"잘못된 레지스터: {register_text}")

    return immediate, register_number


def encode_m_type(mnemonic, rd_number, rs1_number, rs2_number):
    machine_code = (
        (M_TYPE_FUNCT7 << 25)
        | (rs2_number << 20)
        | (rs1_number << 15)
        | (M_TYPE_FUNCT3[mnemonic] << 12)
        | (rd_number << 7)
        | OPCODE_M
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def encode_csr(mnemonic, rd_number, csr_address, source):
    machine_code = (
        (csr_address << 20)
        | (source << 15)
        | (CSR_FUNCT3[mnemonic] << 12)
        | (rd_number << 7)
        | OPCODE_CSR
    )

    return (machine_code & 0xFFFFFFFF).to_bytes(4, "little")


def encode_fence(pred, succ):
    pred_bits = 0
    succ_bits = 0

    for char in pred:
        if char not in "iorw":
            raise ValueError(f"잘못된 fence pred 값: {pred}")

        pred_bits |= {"i": 8, "o": 4, "r": 2, "w": 1}[char]

    for char in succ:
        if char not in "iorw":
            raise ValueError(f"잘못된 fence succ 값: {succ}")

        succ_bits |= {"i": 8, "o": 4, "r": 2, "w": 1}[char]

    machine_code = (
        (pred_bits << 24)
        | (succ_bits << 20)
        | OPCODE_FENCE
    )

    return machine_code.to_bytes(4, "little")


def get_symbol_address(label):
    return symbol_table.get(label)


def get_alignment_padding(current_offset, operands):
    if len(operands) != 1:
        raise ValueError(".align은 정렬값 하나만 입력해야 합니다.")

    alignment_power = parse_immediate_value(operands[0])

    if not 0 <= alignment_power <= 31:
        raise ValueError(".align 값은 0~31이어야 합니다.")

    alignment = 1 << alignment_power

    return (-current_offset) % alignment


def get_data_directive_size(mnemonic, operands):
    if mnemonic == ".byte":
        return len(operands)

    elif mnemonic == ".half":
        return len(operands) * 2

    elif mnemonic == ".word":
        return len(operands) * 4

    elif mnemonic == ".space":
        if len(operands) != 1:
            raise ValueError(".space는 크기 하나만 입력해야 합니다.")

        size = parse_immediate_value(operands[0])

        if size < 0:
            raise ValueError(".space 크기는 0 이상이어야 합니다.")

        return size

    elif mnemonic == ".ascii":
        if len(operands) != 1:
            raise ValueError(".ascii는 문자열 하나만 입력해야 합니다.")

        return len(parse_string_directive(operands[0]))

    elif mnemonic == ".asciz":
        if len(operands) != 1:
            raise ValueError(".asciz는 문자열 하나만 입력해야 합니다.")

        return len(parse_string_directive(operands[0])) + 1

    raise ValueError(f"지원하지 않는 데이터 지시어: {mnemonic}")


def parse_string_directive(operand_text):
    try:
        value = ast.literal_eval(operand_text.strip())

        if not isinstance(value, str):
            raise ValueError("문자열이 아닙니다.")

        return value.encode("utf-8")

    except (SyntaxError, ValueError):
        raise ValueError(f"잘못된 문자열 형식: {operand_text}")


def parse_line_parts(line):
    split_line = line.split(None, 1)

    mnemonic = split_line[0]
    operand_text = split_line[1].strip() if len(split_line) > 1 else ""

    if mnemonic in {".ascii", ".asciz"}:
        return [mnemonic, operand_text]

    operands = []
    current_operand = ""
    quote = None
    escape = False
    parentheses = 0

    for character in operand_text:
        if escape:
            current_operand += character
            escape = False
            continue

        if character == "\\":
            current_operand += character
            escape = True
            continue

        if quote:
            current_operand += character

            if character == quote:
                quote = None

            continue

        if character in {"'", '"'}:
            quote = character
            current_operand += character

        elif character == "(":
            parentheses += 1
            current_operand += character

        elif character == ")":
            parentheses -= 1
            current_operand += character

        elif character == "," and parentheses == 0:
            operands.append(current_operand.strip())
            current_operand = ""

        else:
            current_operand += character

    if current_operand.strip():
        operands.append(current_operand.strip())

    if len(operands) == 1 and "," not in operand_text:
        operands = operand_text.split()

    return [mnemonic] + operands


def parse_equ_value(value_text):
    return parse_immediate_value(value_text)


def parse_byte_value(value_text):
    value_text = value_text.strip()

    if value_text.startswith("'") and value_text.endswith("'"):
        try:
            character = ast.literal_eval(value_text)

            if not isinstance(character, str) or len(character) != 1:
                raise ValueError("한 글자만 사용할 수 있습니다.")

            return ord(character)

        except (SyntaxError, ValueError):
            raise ValueError(f"잘못된 문자 상수: {value_text}")

    try:
        return int(value_text, 0)

    except ValueError:
        return parse_immediate_value(value_text)


def remove_comment(line):
    in_string = False
    quote = None
    escape = False

    for index, character in enumerate(line):
        if escape:
            escape = False
            continue

        if character == "\\":
            escape = True
            continue

        if in_string:
            if character == quote:
                in_string = False

        elif character in {"'", '"'}:
            in_string = True
            quote = character

        elif character == "#":
            return line[:index].strip()

    return line.strip()


def parse_immediate_value(value_text):
    value_text = value_text.strip()

    if value_text in symbol_table:
        return symbol_table[value_text]

    binary_operations = {
        ast.Add: lambda a, b: a + b,
        ast.Sub: lambda a, b: a - b,
        ast.Mult: lambda a, b: a * b,
        ast.BitOr: lambda a, b: a | b,
        ast.BitAnd: lambda a, b: a & b,
        ast.BitXor: lambda a, b: a ^ b,
        ast.LShift: lambda a, b: a << b,
        ast.RShift: lambda a, b: a >> b,
        ast.FloorDiv: lambda a, b: a // b,
        ast.Mod: lambda a, b: a % b,
        ast.Div: lambda a, b: a // b,
    }

    unary_operations = {
        ast.UAdd: lambda a: +a,
        ast.USub: lambda a: -a,
        ast.Invert: lambda a: ~a
    }

    def evaluate(node):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, int):
                return node.value

            if isinstance(node.value, str) and len(node.value) == 1:
                return ord(node.value)

        elif isinstance(node, ast.Name):
            if node.id not in symbol_table:
                raise ValueError(f"정의되지 않은 상수: {node.id}")

            return symbol_table[node.id]

        elif isinstance(node, ast.BinOp):
            operation = binary_operations.get(type(node.op))

            if operation is None:
                raise ValueError("지원하지 않는 수식 연산자")

            return operation(
                evaluate(node.left),
                evaluate(node.right)
            )

        elif isinstance(node, ast.UnaryOp):
            operation = unary_operations.get(type(node.op))

            if operation is None:
                raise ValueError("지원하지 않는 수식 연산자")

            return operation(evaluate(node.operand))

        raise ValueError(f"잘못된 즉시값: {value_text}")

    try:
        expression = ast.parse(value_text, mode="eval")
        return evaluate(expression.body)

    except (SyntaxError, TypeError, ZeroDivisionError, OverflowError):
        raise ValueError(f"잘못된 즉시값: {value_text}")


def split_label(line):
    in_string = False
    quote = None
    escape = False

    for index, character in enumerate(line):
        if escape:
            escape = False
            continue

        if character == "\\":
            escape = True
            continue

        if in_string:
            if character == quote:
                in_string = False

        elif character in {"'", '"'}:
            in_string = True
            quote = character

        elif character == ":":
            label = line[:index].strip()
            remaining = line[index + 1:].strip()
            return label, remaining

    return None, line.strip()


# ============================================================
# [Pass 1] 레이블 주소 수집
# ============================================================

current_section = "text"

data_symbols = {}
bss_symbols = {}

PREDEFINED_SYMBOL_NAMES = {
    "TEXT_START",
    "_data_start",
    "_bss_start",
    "_bss_end",
    "_stack_top"
}

symbol_table["_stack_top"] = 0x00040000


# ------------------------------------------------------------
# .equ 수식 수집 및 계산
# ------------------------------------------------------------

equ_expressions = {}

for number, line in enumerate(lines, start=1):
    line = remove_comment(line)

    if not line:
        continue

    _, remaining_line = split_label(line)

    if not remaining_line:
        continue

    parts = parse_line_parts(remaining_line)

    if parts[0] != ".equ":
        continue

    operands = parts[1:]

    if len(operands) != 2:
        raise ValueError(
            f"{number}번째 줄: .equ는 이름과 값이 필요합니다."
        )

    symbol_name = operands[0]

    if (
        symbol_name in symbol_table
        or symbol_name in PREDEFINED_SYMBOL_NAMES
        or symbol_name in equ_expressions
    ):
        raise ValueError(
            f"{number}번째 줄: 중복된 심볼: {symbol_name}"
        )

    equ_expressions[symbol_name] = (operands[1], number)


# 선언 순서와 관계없이 .equ 계산
unresolved_equ = dict(equ_expressions)

while unresolved_equ:
    resolved_names = []

    for symbol_name, (expression, number) in unresolved_equ.items():
        try:
            symbol_value = parse_equ_value(expression)

            if not -(2**31) <= symbol_value <= 0xFFFFFFFF:
                raise ValueError(
                    f"{number}번째 줄: .equ 상수 범위 초과: {symbol_value}"
                )

            symbol_table[symbol_name] = symbol_value
            resolved_names.append(symbol_name)

        except ValueError:
            continue

    for symbol_name in resolved_names:
        del unresolved_equ[symbol_name]

    if not resolved_names:
        symbol_name, (expression, number) = next(
            iter(unresolved_equ.items())
        )

        raise ValueError(
            f"{number}번째 줄: .equ 수식을 계산할 수 없습니다: "
            f"{symbol_name} = {expression}"
        )


# ------------------------------------------------------------
# 명령어 및 영역 주소 계산
# ------------------------------------------------------------

for number, line in enumerate(lines, start=1):
    line = remove_comment(line)

    if not line:
        continue

    label, remaining_line = split_label(line)

    if label is not None:
        line = remaining_line

        if not label:
            raise ValueError(f"{number}번째 줄: 잘못된 라벨")

        if (
            label in symbol_table
            or label in data_symbols
            or label in bss_symbols
            or label in PREDEFINED_SYMBOL_NAMES
        ):
            raise ValueError(f"{number}번째 줄: 중복된 라벨: {label}")

        if current_section == "text":
            symbol_table[label] = text_location_counter
        elif current_section == "data":
            data_symbols[label] = data_location_counter
        elif current_section == "bss":
            bss_symbols[label] = bss_location_counter

        if not line:
            continue

    parts = parse_line_parts(line)
    mnemonic = parts[0]
    operands = parts[1:]

    if mnemonic == ".equ":
        continue

    if mnemonic == ".text":
        current_section = "text"
        continue

    if mnemonic == ".align":
        if current_section == "text":
            text_location_counter += get_alignment_padding(
                text_location_counter, operands
            )
        elif current_section == "data":
            data_location_counter += get_alignment_padding(
                data_location_counter, operands
            )
        elif current_section == "bss":
            bss_location_counter += get_alignment_padding(
                bss_location_counter, operands
            )
        continue

    if mnemonic == ".space":
        space_size = get_data_directive_size(mnemonic, operands)

        if current_section == "text":
            text_location_counter += space_size
        elif current_section == "data":
            data_location_counter += space_size
        elif current_section == "bss":
            bss_location_counter += space_size

        continue

    elif mnemonic == ".data":
        current_section = "data"
        continue

    elif mnemonic == ".bss":
        current_section = "bss"
        continue

    if current_section == "data":
        if mnemonic == ".half" and data_location_counter % 2 != 0:
            print(
                f"{number}번째 줄: 경고: "
                ".half 데이터가 2바이트 정렬되지 않았습니다."
            )

        data_location_counter += get_data_directive_size(
            mnemonic, operands
        )
        continue

    if current_section == "bss":
        raise ValueError(
            f"{number}번째 줄: .bss에서는 .space만 사용할 수 있습니다."
        )

    if mnemonic in {".global", ".globl"}:
        continue

    if mnemonic.startswith("."):
        raise ValueError(
            f"{number}번째 줄: 지원하지 않는 지시어: {mnemonic}"
        )

    if mnemonic not in supported_instructions:
        raise ValueError(
            f"{number}번째 줄: 지원하지 않는 명령어: {mnemonic}"
        )

    if mnemonic == "li":
        if len(parts) != 3:
            raise ValueError(
                f"{number}번째 줄: li는 피연산자 2개가 필요합니다."
            )

        immediate = parse_immediate_value(parts[2])

        if not -2147483648 <= immediate <= 0xFFFFFFFF:
            raise ValueError(f"{number}번째 줄: li 즉시값 범위 초과")

        if immediate >= 0x80000000:
            immediate -= 0x100000000

        text_location_counter += (
            4 if -2048 <= immediate <= 2047 else 8
        )

    elif mnemonic in {"la", "lla"}:
        if len(parts) != 3:
            raise ValueError(
                f"{number}번째 줄: {mnemonic}은 피연산자 2개가 필요합니다."
            )

        text_location_counter += 8

    elif mnemonic == "call":
        if len(parts) != 2:
            raise ValueError(
                f"{number}번째 줄: call은 피연산자 1개가 필요합니다."
            )

        text_location_counter += 8

    elif mnemonic == "jal":
        if len(parts) not in {2, 3}:
            raise ValueError(
                f"{number}번째 줄: jal은 피연산자 1개 또는 2개가 필요합니다."
            )

        text_location_counter += 4

    else:
        text_location_counter += 4


if "_start" not in symbol_table:
    raise ValueError("_start 라벨이 없습니다.")

if symbol_table["_start"] != TEXT_START:
    raise ValueError("_start는 .text의 첫 주소에 있어야 합니다.")


# ------------------------------------------------------------
# 데이터 및 BSS 주소 재계산
# ------------------------------------------------------------

def recalculate_section_layout(target_section, start_address):
    current_section = "text"
    current_address = start_address
    section_symbols = {}

    for line in lines:
        line = remove_comment(line)

        if not line:
            continue

        label, remaining_line = split_label(line)

        if label is not None and current_section == target_section:
            section_symbols[label] = current_address

        if not remaining_line:
            continue

        parts = parse_line_parts(remaining_line)
        mnemonic = parts[0]
        operands = parts[1:]

        if mnemonic == ".text":
            current_section = "text"
            continue
        elif mnemonic == ".data":
            current_section = "data"
            continue
        elif mnemonic == ".bss":
            current_section = "bss"
            continue

        if current_section != target_section:
            continue

        if mnemonic in {".equ", ".global", ".globl"}:
            continue

        if mnemonic == ".align":
            current_address += get_alignment_padding(
                current_address, operands
            )

        elif mnemonic == ".space":
            current_address += get_data_directive_size(
                mnemonic, operands
            )

        elif target_section == "data":
            current_address += get_data_directive_size(
                mnemonic, operands
            )

    return current_address - start_address, section_symbols


DATA_START = (text_location_counter + 15) & ~15

data_location_counter, data_symbols = recalculate_section_layout(
    "data", DATA_START
)

BSS_START = (DATA_START + data_location_counter + 15) & ~15

bss_location_counter, bss_symbols = recalculate_section_layout(
    "bss", BSS_START
)

BSS_END = BSS_START + bss_location_counter

symbol_table["TEXT_START"] = TEXT_START
symbol_table["_data_start"] = DATA_START
symbol_table["_bss_start"] = BSS_START
symbol_table["_bss_end"] = BSS_END
symbol_table["_stack_top"] = 0x00040000

for label, address in data_symbols.items():
    symbol_table[label] = address

for label, address in bss_symbols.items():
    symbol_table[label] = address


print("\n========== 메모리 영역 정보 ==========")
print(f".text 시작 주소 : 0x{TEXT_START:08X}")
print(f".text 크기      : {text_location_counter - TEXT_START} bytes")
print(f".data 시작 주소 : 0x{DATA_START:08X}")
print(f".data 크기      : {data_location_counter} bytes")
print(f".bss 시작 주소  : 0x{BSS_START:08X}")
print(f".bss 크기       : {bss_location_counter} bytes")
print(f".bss 끝 주소    : 0x{BSS_END:08X}")
print(f"스택 시작 주소  : 0x{symbol_table['_stack_top']:08X}")
print("======================================\n")

print("\n========== 심볼 테이블 ==========")

for label, address in symbol_table.items():
    print(f"{label:<15} : 0x{address:08X}")

print("=================================\n")


# ============================================================
# [Pass 2] 기계어 생성
# ============================================================

machine_code_list = []
data_code_list = []

current_address = TEXT_START
current_data_address = DATA_START

pass2_success = True
current_section = "text"

for line_number, line in enumerate(lines, start=1):
    original_line = line.rstrip()

    try:
        line = remove_comment(line)

        # 라벨 기록
        clean_line = line.strip()
        label, remaining_line = split_label(clean_line)

        if label is not None and label in symbol_table:
            label_address = symbol_table[label]

            listing_lines.append(
                f"{label_address:08X}  "
                f"{'':<24}  "
                f"{label}:"
            )

        if not line:
            continue

        _, line = split_label(line)

        if not line:
            continue

        parts = parse_line_parts(line)
        mnemonic = parts[0]
        operands = parts[1:]

        if mnemonic == ".equ":
            continue

        if mnemonic == ".text":
            current_section = "text"
            continue

        elif mnemonic == ".data":
            current_section = "data"
            continue

        elif mnemonic == ".bss":
            current_section = "bss"
            continue

        elif mnemonic in {".globl", ".global"}:
            continue

        # ----------------------------------------------------
        # .align
        # ----------------------------------------------------

        elif mnemonic == ".align":
            if current_section == "text":
                padding_size = get_alignment_padding(
                    current_address, operands
                )

                if padding_size > 0:
                    padding_bytes = bytes(padding_size)
                    machine_code_list.append(padding_bytes)

                    listing_lines.append(
                        f"{current_address:08X}  "
                        f"{padding_bytes.hex(' ').upper():<24}  "
                        f".align padding"
                    )

                    current_address += padding_size

            elif current_section == "data":
                padding_size = get_alignment_padding(
                    current_data_address, operands
                )

                if padding_size > 0:
                    padding_bytes = bytes(padding_size)
                    data_code_list.append(padding_bytes)

                    listing_lines.append(
                        f"{current_data_address:08X}  "
                        f"{padding_bytes.hex(' ').upper():<24}  "
                        f".align padding"
                    )

                    current_data_address += padding_size

            elif current_section == "bss":
                padding_size = get_alignment_padding(
                    BSS_START + (
                        current_data_address - DATA_START
                    ),
                    operands
                )

                if padding_size > 0:
                    listing_lines.append(
                        f"{BSS_START:08X}  "
                        f"{'':<24}  "
                        f".bss alignment reserved: {padding_size} bytes"
                    )

            continue

        # ----------------------------------------------------
        # .space
        # ----------------------------------------------------

        elif mnemonic == ".space":
            space_size = get_data_directive_size(
                mnemonic, operands
            )

            if current_section == "text":
                space_bytes = bytes(space_size)
                machine_code_list.append(space_bytes)

                if space_size > 0:
                    listing_lines.append(
                        f"{current_address:08X}  "
                        f"{space_bytes.hex(' ').upper():<24}  "
                        f".space {space_size}"
                    )

                current_address += space_size

            elif current_section == "data":
                space_bytes = bytes(space_size)
                data_code_list.append(space_bytes)

                if space_size > 0:
                    listing_lines.append(
                        f"{current_data_address:08X}  "
                        f"{space_bytes.hex(' ').upper():<24}  "
                        f".space {space_size}"
                    )

                current_data_address += space_size

            elif current_section == "bss":
                listing_lines.append(
                    f"{BSS_START:08X}  "
                    f"{'':<24}  "
                    f".bss reserved: {space_size} bytes"
                )

            continue

        # ----------------------------------------------------
        # DATA 영역
        # ----------------------------------------------------

        if current_section == "data":

            if mnemonic in {".ascii", ".asciz"}:
                if len(operands) != 1:
                    raise ValueError(
                        f"{mnemonic}는 문자열 하나만 입력해야 합니다."
                    )

                string_bytes = parse_string_directive(
                    operands[0]
                )

                if mnemonic == ".asciz":
                    string_bytes += b"\x00"

                data_code_list.append(string_bytes)

                listing_lines.append(
                    f"{current_data_address:08X}  "
                    f"{string_bytes.hex(' ').upper():<24}  "
                    f"{original_line.strip()}"
                )

                current_data_address += len(string_bytes)

            elif mnemonic in {".byte", ".half", ".word"}:
                size = {
                    ".byte": 1,
                    ".half": 2,
                    ".word": 4
                }[mnemonic]

                for operand in operands:
                    if mnemonic == ".byte" and operand.startswith("'"):
                        value = parse_byte_value(operand)

                    elif operand in symbol_table:
                        value = symbol_table[operand]

                    elif mnemonic == ".byte":
                        value = parse_byte_value(operand)

                    else:
                        value = parse_immediate_value(operand)

                    minimum = -(1 << (size * 8 - 1))
                    maximum = (1 << (size * 8)) - 1

                    if not minimum <= value <= maximum:
                        raise ValueError(
                            f"{mnemonic} 데이터 범위 초과: {value}"
                        )

                    data_bytes = (
                        value & ((1 << (size * 8)) - 1)
                    ).to_bytes(size, "little")

                    data_code_list.append(data_bytes)

                    listing_lines.append(
                        f"{current_data_address:08X}  "
                        f"{data_bytes.hex(' ').upper():<24}  "
                        f"{mnemonic} {operand}"
                    )

                    current_data_address += size

            else:
                raise ValueError(
                    f"지원하지 않는 데이터 지시어: {mnemonic}"
                )

            continue

        # ----------------------------------------------------
        # BSS 영역
        # ----------------------------------------------------

        if current_section == "bss":
            if mnemonic != ".space":
                raise ValueError(
                    f"{line_number}번째 줄: "
                    ".bss에서는 .space만 사용할 수 있습니다."
                )

            continue

        if mnemonic not in INSTRUCTIONS:
            raise ValueError(f"지원하지 않는 명령어: {mnemonic}")

        # ----------------------------------------------------
        # CSR 가상 명령어 변환
        # ----------------------------------------------------

        if mnemonic == "csrr":
            mnemonic = "csrrs"
            operands = [operands[0], operands[1], "x0"]

        elif mnemonic == "csrw":
            mnemonic = "csrrw"
            operands = ["x0", operands[0], operands[1]]

        elif mnemonic == "csrs":
            mnemonic = "csrrs"
            operands = ["x0", operands[0], operands[1]]

        elif mnemonic == "csrsi":
            mnemonic = "csrrsi"
            operands = ["x0", operands[0], operands[1]]

        elif mnemonic == "csrci":
            mnemonic = "csrrci"
            operands = ["x0", operands[0], operands[1]]

        # ----------------------------------------------------
        # 피연산자 개수 검사
        # ----------------------------------------------------

        expected_count = instruction_operand_counts[mnemonic]

        if mnemonic == "jal":
            if len(operands) not in {1, 2}:
                raise ValueError(
                    "jal은 피연산자 1개 또는 2개가 필요합니다."
                )

        elif mnemonic == "fence":
            if len(operands) not in {0, 2}:
                raise ValueError(
                    "fence는 피연산자를 생략하거나 2개 입력해야 합니다."
                )

        elif mnemonic == "jalr":
            if len(operands) not in {2, 3}:
                raise ValueError(
                    "jalr은 피연산자 2개 또는 3개가 필요합니다."
                )

        elif len(operands) != expected_count:
            raise ValueError(
                f"{mnemonic} 피연산자 개수 오류 "
                f"(필요: {expected_count}, 입력: {len(operands)})"
            )

        # ----------------------------------------------------
        # CSR
        # ----------------------------------------------------

        if INSTRUCTIONS[mnemonic]["type"] == "CSR":
            rd_number = get_register_number(operands[0])

            if rd_number is None:
                raise ValueError(
                    f"잘못된 레지스터: {operands[0]}"
                )

            csr_name = operands[1]

            if csr_name in CSR_REGISTERS:
                csr_address = CSR_REGISTERS[csr_name]
            else:
                csr_address = parse_immediate_value(csr_name)

            if not 0 <= csr_address <= 0xFFF:
                raise ValueError(
                    "CSR 주소는 0~0xFFF 범위여야 합니다."
                )

            if mnemonic in {"csrrw", "csrrs", "csrrc"}:
                source = get_register_number(operands[2])

                if source is None:
                    raise ValueError(
                        f"잘못된 레지스터: {operands[2]}"
                    )
            else:
                source = parse_immediate_value(operands[2])

                if not 0 <= source <= 31:
                    raise ValueError(
                        "CSR 즉시값은 0~31이어야 합니다."
                    )

            machine_bytes = encode_csr(
                mnemonic, rd_number, csr_address, source
            )

        # ----------------------------------------------------
        # R-type
        # ----------------------------------------------------

        elif INSTRUCTIONS[mnemonic]["type"] == "R":
            rd_number = get_register_number(operands[0])
            rs1_number = get_register_number(operands[1])
            rs2_number = get_register_number(operands[2])

            if None in (rd_number, rs1_number, rs2_number):
                raise ValueError("잘못된 레지스터")

            machine_bytes = encode_r_type(
                mnemonic, rd_number, rs1_number, rs2_number
            )

        # ----------------------------------------------------
        # M-type
        # ----------------------------------------------------

        elif INSTRUCTIONS[mnemonic]["type"] == "M":
            rd_number = get_register_number(operands[0])
            rs1_number = get_register_number(operands[1])
            rs2_number = get_register_number(operands[2])

            if None in (rd_number, rs1_number, rs2_number):
                raise ValueError("잘못된 레지스터")

            machine_bytes = encode_m_type(
                mnemonic, rd_number, rs1_number, rs2_number
            )

        # ----------------------------------------------------
        # I-type
        # ----------------------------------------------------

        elif (
            INSTRUCTIONS[mnemonic]["type"] == "I"
            and mnemonic != "jalr"
        ):
            rd_number = get_register_number(operands[0])
            rs1_number = get_register_number(operands[1])

            if rd_number is None or rs1_number is None:
                raise ValueError("잘못된 레지스터")

            immediate = parse_immediate_value(operands[2])

            if mnemonic in {"slli", "srli", "srai"}:
                if not 0 <= immediate <= 31:
                    raise ValueError(
                        "시프트 즉시값은 0~31이어야 합니다."
                    )
            elif not -2048 <= immediate <= 2047:
                raise ValueError(
                    "즉시값은 -2048~2047이어야 합니다."
                )

            machine_bytes = encode_i_type(
                mnemonic, rd_number, rs1_number, immediate
            )

        # ----------------------------------------------------
        # JALR
        # ----------------------------------------------------

        elif mnemonic == "jalr":
            rd_number = get_register_number(operands[0])

            if rd_number is None:
                raise ValueError("잘못된 레지스터")

            if len(operands) == 2:
                immediate, rs1_number = parse_memory_operand(
                    operands[1]
                )

            else:
                rs1_number = get_register_number(operands[1])

                if rs1_number is None:
                    raise ValueError("잘못된 레지스터")

                immediate = parse_immediate_value(operands[2])

                if not -2048 <= immediate <= 2047:
                    raise ValueError(
                        "JALR 즉시값은 -2048~2047이어야 합니다."
                    )

            machine_bytes = encode_jalr(
                rd_number, rs1_number, immediate
            )

        # ----------------------------------------------------
        # B-type
        # ----------------------------------------------------

        elif INSTRUCTIONS[mnemonic]["type"] == "B":
            rs1_number = get_register_number(operands[0])
            rs2_number = get_register_number(operands[1])

            if rs1_number is None or rs2_number is None:
                raise ValueError("잘못된 레지스터")

            target_address = get_symbol_address(operands[2])

            if target_address is None:
                raise ValueError(
                    f"정의되지 않은 레이블: {operands[2]}"
                )

            offset = target_address - current_address

            if offset % 2 != 0 or not -4096 <= offset <= 4094:
                raise ValueError("Branch 주소 범위 초과")

            machine_bytes = encode_branch(
                mnemonic, rs1_number, rs2_number, offset
            )

        # ----------------------------------------------------
        # LOAD
        # ----------------------------------------------------

        elif INSTRUCTIONS[mnemonic]["type"] == "LOAD":
            rd_number = get_register_number(operands[0])

            if rd_number is None:
                raise ValueError(
                    f"잘못된 레지스터: {operands[0]}"
                )

            immediate, rs1_number = parse_memory_operand(
                operands[1]
            )

            machine_bytes = encode_load(
                mnemonic, rd_number, rs1_number, immediate
            )

        # ----------------------------------------------------
        # STORE
        # ----------------------------------------------------

        elif INSTRUCTIONS[mnemonic]["type"] == "STORE":
            rs2_number = get_register_number(operands[0])

            if rs2_number is None:
                raise ValueError(
                    f"잘못된 레지스터: {operands[0]}"
                )

            immediate, rs1_number = parse_memory_operand(
                operands[1]
            )

            machine_bytes = encode_store(
                mnemonic, rs1_number, rs2_number, immediate
            )

        # ----------------------------------------------------
        # U-type
        # ----------------------------------------------------

        elif INSTRUCTIONS[mnemonic]["type"] == "U":
            rd_number = get_register_number(operands[0])

            if rd_number is None:
                raise ValueError(
                    f"잘못된 레지스터: {operands[0]}"
                )

            immediate = parse_immediate_value(operands[1])

            if not 0 <= immediate <= 0xFFFFF:
                raise ValueError(
                    "U-type 즉시값은 0~0xFFFFF이어야 합니다."
                )

            if mnemonic == "lui":
                machine_bytes = encode_lui(rd_number, immediate)
            else:
                machine_bytes = encode_auipc(rd_number, immediate)

        # ----------------------------------------------------
        # J-type: jal label / jal rd, label
        # ----------------------------------------------------

        elif INSTRUCTIONS[mnemonic]["type"] == "J":
            if len(operands) == 1:
                rd_number = 1
                target_label = operands[0]

            else:
                rd_number = get_register_number(operands[0])

                if rd_number is None:
                    raise ValueError(
                        f"잘못된 레지스터: {operands[0]}"
                    )

                target_label = operands[1]

            target_address = get_symbol_address(target_label)

            if target_address is None:
                raise ValueError(
                    f"정의되지 않은 레이블: {target_label}"
                )

            offset = target_address - current_address

            if offset % 2 != 0 or not -1048576 <= offset <= 1048574:
                raise ValueError("JAL 주소 범위 초과")

            machine_bytes = encode_jal(rd_number, offset)

        # ----------------------------------------------------
        # SYSTEM
        # ----------------------------------------------------

        elif INSTRUCTIONS[mnemonic]["type"] == "SYSTEM":
            machine_bytes = encode_system(mnemonic)

        elif mnemonic == "fence":
            if len(operands) == 0:
                pred = "iorw"
                succ = "iorw"
            else:
                pred = operands[0]
                succ = operands[1]

            machine_bytes = encode_fence(pred, succ)

        elif mnemonic == "fence.i":
            machine_bytes = FENCE_I_CODE.to_bytes(4, "little")

        # ----------------------------------------------------
        # PSEUDO 명령어
        # ----------------------------------------------------

        elif mnemonic == "nop":
            machine_bytes = encode_i_type("addi", 0, 0, 0)

        elif mnemonic == "mv":
            rd_number = get_register_number(operands[0])
            rs1_number = get_register_number(operands[1])

            if rd_number is None or rs1_number is None:
                raise ValueError("잘못된 레지스터")

            machine_bytes = encode_i_type(
                "addi", rd_number, rs1_number, 0
            )

        elif mnemonic == "li":
            rd_number = get_register_number(operands[0])

            if rd_number is None:
                raise ValueError(
                    f"잘못된 레지스터: {operands[0]}"
                )

            immediate = parse_immediate_value(operands[1])

            if not -2147483648 <= immediate <= 0xFFFFFFFF:
                raise ValueError(
                    "li 즉시값은 32비트 범위여야 합니다."
                )

            if immediate >= 0x80000000:
                immediate -= 0x100000000

            if -2048 <= immediate <= 2047:
                machine_bytes = encode_i_type(
                    "addi", rd_number, 0, immediate
                )

            else:
                upper_immediate = (immediate + 0x800) >> 12
                lower_immediate = immediate - (
                    upper_immediate << 12
                )

                lui_bytes = encode_lui(
                    rd_number, upper_immediate
                )

                addi_bytes = encode_i_type(
                    "addi",
                    rd_number,
                    rd_number,
                    lower_immediate
                )

                machine_bytes = lui_bytes + addi_bytes

        elif mnemonic in {"la", "lla"}:
            rd_number = get_register_number(operands[0])

            if rd_number is None:
                raise ValueError(
                    f"잘못된 레지스터: {operands[0]}"
                )

            target_address = get_symbol_address(operands[1])

            if target_address is None:
                raise ValueError(
                    f"정의되지 않은 라벨: {operands[1]}"
                )

            offset = target_address - current_address

            if not -2147483648 <= offset <= 2147483647:
                raise ValueError(
                    "la/lla 주소 범위를 벗어났습니다."
                )

            upper_immediate = (offset + 0x800) >> 12
            lower_immediate = offset - (
                upper_immediate << 12
            )

            auipc_bytes = encode_auipc(
                rd_number, upper_immediate
            )

            addi_bytes = encode_i_type(
                "addi",
                rd_number,
                rd_number,
                lower_immediate
            )

            machine_bytes = auipc_bytes + addi_bytes

        elif mnemonic == "not":
            rd_number = get_register_number(operands[0])
            rs1_number = get_register_number(operands[1])

            if rd_number is None or rs1_number is None:
                raise ValueError("잘못된 레지스터")

            machine_bytes = encode_i_type(
                "xori", rd_number, rs1_number, -1
            )

        elif mnemonic == "neg":
            rd_number = get_register_number(operands[0])
            rs2_number = get_register_number(operands[1])

            if rd_number is None or rs2_number is None:
                raise ValueError("잘못된 레지스터")

            machine_bytes = encode_r_type(
                "sub", rd_number, 0, rs2_number
            )

        elif mnemonic in {"seqz", "snez", "sgtz", "sltz"}:
            rd_number = get_register_number(operands[0])
            rs_number = get_register_number(operands[1])

            if rd_number is None or rs_number is None:
                raise ValueError("잘못된 레지스터")

            if mnemonic == "seqz":
                machine_bytes = encode_i_type(
                    "sltiu", rd_number, rs_number, 1
                )

            elif mnemonic == "snez":
                machine_bytes = encode_r_type(
                    "sltu", rd_number, 0, rs_number
                )

            elif mnemonic == "sgtz":
                machine_bytes = encode_r_type(
                    "slt", rd_number, 0, rs_number
                )

            else:
                machine_bytes = encode_r_type(
                    "slt", rd_number, rs_number, 0
                )

        elif mnemonic == "j":
            target_address = get_symbol_address(operands[0])

            if target_address is None:
                raise ValueError(
                    f"정의되지 않은 레이블: {operands[0]}"
                )

            offset = target_address - current_address

            if offset % 2 != 0 or not -1048576 <= offset <= 1048574:
                raise ValueError("J 주소 범위 초과")

            machine_bytes = encode_jal(0, offset)

        elif mnemonic == "call":
            target_address = get_symbol_address(operands[0])

            if target_address is None:
                raise ValueError(
                    f"정의되지 않은 레이블: {operands[0]}"
                )

            offset = target_address - current_address

            if not -2147483648 <= offset <= 2147483647:
                raise ValueError("CALL 주소 범위 초과")

            upper_immediate = (offset + 0x800) >> 12
            lower_immediate = offset - (
                upper_immediate << 12
            )

            auipc_bytes = encode_auipc(1, upper_immediate)
            jalr_bytes = encode_jalr(
                1, 1, lower_immediate
            )

            machine_bytes = auipc_bytes + jalr_bytes

        elif mnemonic == "jr":
            rs1_number = get_register_number(operands[0])

            if rs1_number is None:
                raise ValueError("잘못된 레지스터")

            machine_bytes = encode_jalr(0, rs1_number, 0)

        elif mnemonic == "ret":
            machine_bytes = encode_jalr(0, 1, 0)

        elif mnemonic in {
            "beqz", "bnez", "blez",
            "bgez", "bltz", "bgtz"
        }:
            rs1_number = get_register_number(operands[0])

            if rs1_number is None:
                raise ValueError("잘못된 레지스터")

            target_address = get_symbol_address(operands[1])

            if target_address is None:
                raise ValueError(
                    f"정의되지 않은 레이블: {operands[1]}"
                )

            offset = target_address - current_address

            if offset % 2 != 0 or not -4096 <= offset <= 4094:
                raise ValueError("Branch 주소 범위 초과")

            if mnemonic == "beqz":
                machine_bytes = encode_branch(
                    "beq", rs1_number, 0, offset
                )
            elif mnemonic == "bnez":
                machine_bytes = encode_branch(
                    "bne", rs1_number, 0, offset
                )
            elif mnemonic == "blez":
                machine_bytes = encode_branch(
                    "bge", 0, rs1_number, offset
                )
            elif mnemonic == "bgez":
                machine_bytes = encode_branch(
                    "bge", rs1_number, 0, offset
                )
            elif mnemonic == "bltz":
                machine_bytes = encode_branch(
                    "blt", rs1_number, 0, offset
                )
            elif mnemonic == "bgtz":
                machine_bytes = encode_branch(
                    "blt", 0, rs1_number, offset
                )

        elif mnemonic in {"bgt", "ble", "bgtu", "bleu"}:
            rs1_number = get_register_number(operands[0])
            rs2_number = get_register_number(operands[1])

            if rs1_number is None or rs2_number is None:
                raise ValueError("잘못된 레지스터")

            target_address = get_symbol_address(operands[2])

            if target_address is None:
                raise ValueError(
                    f"정의되지 않은 레이블: {operands[2]}"
                )

            offset = target_address - current_address

            if offset % 2 != 0 or not -4096 <= offset <= 4094:
                raise ValueError("Branch 주소 범위 초과")

            if mnemonic == "bgt":
                machine_bytes = encode_branch(
                    "blt", rs2_number, rs1_number, offset
                )
            elif mnemonic == "ble":
                machine_bytes = encode_branch(
                    "bge", rs2_number, rs1_number, offset
                )
            elif mnemonic == "bgtu":
                machine_bytes = encode_branch(
                    "bltu", rs2_number, rs1_number, offset
                )
            else:
                machine_bytes = encode_branch(
                    "bgeu", rs2_number, rs1_number, offset
                )

        else:
            raise ValueError(
                f"아직 구현되지 않은 명령어: {mnemonic}"
            )

        machine_code_list.append(machine_bytes)

        listing_lines.append(
            f"{current_address:08X}  "
            f"{machine_bytes.hex(' ').upper():<24}  "
            f"{original_line.strip()}"
        )

        current_address += len(machine_bytes)

    except (ValueError, KeyError, IndexError) as error:
        print(f"{line_number}번째 줄: {error}")
        pass2_success = False
        break


if not pass2_success:
    raise SystemExit(
        "Pass 2 실패: 바이너리 및 목록 파일을 생성하지 않았습니다."
    )


# ============================================================
# [검사] 주소 및 바이너리 검사
# ============================================================

if text_location_counter != current_address:
    raise ValueError(
        "명령어 주소 계산 오류: "
        f"예상 주소 0x{text_location_counter:08X}, "
        f"실제 주소 0x{current_address:08X}"
    )

machine_code_data = b"".join(machine_code_list)

padding_size = DATA_START - current_address

if padding_size < 0:
    raise ValueError("텍스트와 데이터 영역 주소가 겹칩니다.")

machine_code_data += bytes(padding_size)
machine_code_data += b"".join(data_code_list)

if len(data_code_list) and (
    len(b"".join(data_code_list)) != data_location_counter
):
    raise ValueError("데이터 영역 크기 계산 오류")


# ============================================================
# [출력] 바이너리 및 목록 파일 저장
# ============================================================

output_file.parent.mkdir(parents=True, exist_ok=True)

with open(output_file, "wb") as file:
    file.write(machine_code_data)

if output_file.stat().st_size != len(machine_code_data):
    raise ValueError("바이너리 파일 저장 오류")


with open(lst_output_file, "w", encoding="utf-8") as file:
    file.write("주소       기계어                     원본 소스\n")
    file.write("=" * 70 + "\n")

    for listing_line in listing_lines:
        file.write(listing_line + "\n")


print("어셈블리 성공!")
print(f"생성된 파일: {output_file}")
print(f"생성된 목록: {lst_output_file}")
print(f"기계어 크기: {len(machine_code_data)} bytes")