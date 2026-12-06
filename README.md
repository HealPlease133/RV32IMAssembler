\# RV32IM Assembler



Python으로 구현한 RISC-V RV32IM 어셈블러 프로젝트입니다.



본 프로젝트는 RISC-V 어셈블리 소스 코드를 분석하고, 명령어와 데이터를 메모리 주소에 배치한 뒤, 해당 내용을 기계어로 변환하는 어셈블러를 구현하는 것을 목표로 합니다.



어셈블러는 \*\*Two-Pass Assembler(2-Pass Assembler)\*\* 구조를 기반으로 동작합니다.



\- Pass 1: 라벨 및 심볼 주소 계산, 섹션별 크기 계산

\- Pass 2: 주소 정보를 이용한 명령어 기계어 변환

\- Output: 바이너리 파일(`.bin`) 및 Listing 파일(`.lst`) 생성



\## 1. 프로젝트 정보



| 항목 | 내용 |

|---|---|

| 프로젝트명 | RV32IM Assembler |

| 구현 언어 | Python |

| 개발 환경 | Visual Studio 2022 |

| Python 버전 | Python 3.13.5 |

| 대상 아키텍처 | RISC-V RV32IM |

| 어셈블 방식 | Two-Pass Assembler |

| 입력 파일 | Assembly (`.s`) |

| 출력 파일 | Binary (`.bin`), Listing (`.lst`) |

| 실행 파일 | `main.py` |



\## 2. GitHub Repository



\- \*\*Repository:\*\* https://github.com/HealPlease133/RV32IMAssembler

\- \*\*Source Code:\*\* https://github.com/HealPlease133/RV32IMAssembler/blob/main/main.py

\- \*\*Examples:\*\* https://github.com/HealPlease133/RV32IMAssembler/tree/main/examples

\- \*\*Output:\*\* https://github.com/HealPlease133/RV32IMAssembler/tree/main/output

\- \*\*Documentation:\*\* https://github.com/HealPlease133/RV32IMAssembler/tree/main/docs



\## 3. 프로젝트 목표



본 프로젝트의 목표는 어셈블리 언어로 작성된 소스 코드를 분석하여 RISC-V RV32IM 기계어로 변환하는 어셈블러를 구현하는 것입니다.



주요 구현 목표는 다음과 같습니다.



1\. 어셈블리 소스 파일 읽기 및 파싱

2\. 명령어와 피연산자 분석

3\. 레지스터 및 즉시값 검증

4\. 라벨 및 심볼 주소 계산

5\. 섹션별 주소 및 크기 관리

6\. 명령어 형식에 따른 32비트 기계어 인코딩

7\. 분기 및 점프 명령어의 주소 계산

8\. 바이너리 파일 생성

9\. Listing 파일 생성

10\. 잘못된 입력에 대한 오류 검출



\## 4. 프로젝트 구조



```text

RV32IMAssembler/

│

├── main.py

├── RV32IMAssembler.pyproj

├── README.md

├── .gitignore

│

├── examples/

│   ├── asm\_example1.s

│   ├── asm\_example2.s

│   ├── asm\_example3.s

│   ├── asm\_example4.s

│   └── test\_basic.s

│

├── output/

│   ├── test\_basic.bin

│   └── test\_basic.lst

│

└── docs/

&#x20;   ├── PROCESS.md

&#x20;   └── RESULT.md

```



| 파일 | 설명 |

|---|---|

| `main.py` | 어셈블러 구현 코드 |

| `RV32IMAssembler.pyproj` | Visual Studio 프로젝트 설정 |

| `examples/` | 어셈블러 입력 및 검증용 예제 |

| `output/` | 생성된 바이너리 및 Listing 결과 |

| `docs/PROCESS.md` | 구현 과정 및 내부 동작 설명 |

| `docs/RESULT.md` | 테스트 및 검증 결과 |

| `README.md` | 프로젝트 전체 소개 및 사용 방법 |



\## 5. 어셈블러 동작 원리



본 어셈블러는 소스 코드 분석, Pass 1, Pass 2, 출력 파일 생성의 순서로 동작합니다.



\### 5.1. 소스 코드 파싱



입력 파일을 줄 단위로 읽고 명령어, 피연산자, 라벨 및 지시어를 구분합니다.



이 과정에서 주석과 불필요한 공백을 처리하고 명령어별 피연산자 정보를 분석합니다.



\### 5.2. Pass 1: 주소 및 심볼 계산



첫 번째 Pass에서는 명령어를 실제 기계어로 변환하기 전에 각 명령어와 데이터의 주소를 계산합니다.



주요 작업은 다음과 같습니다.



\- 현재 섹션 확인

\- 명령어와 데이터의 크기 계산

\- 라벨 주소 등록

\- 심볼 테이블 구성

\- 섹션별 주소 및 크기 계산

\- 정렬 및 공간 확보 지시어 처리



이 단계에서 구성한 심볼 정보는 Pass 2에서 라벨을 참조하는 명령어를 변환할 때 사용됩니다.



\### 5.3. Pass 2: 기계어 변환



두 번째 Pass에서는 Pass 1에서 계산한 주소와 심볼 정보를 이용하여 실제 기계어를 생성합니다.



RISC-V 명령어 형식에 따라 필요한 필드를 추출하고 32비트 명령어를 구성합니다.



| 형식 | 주요 필드 |

|---|---|

| R-Type | funct7, rs2, rs1, funct3, rd, opcode |

| I-Type | immediate, rs1, funct3, rd, opcode |

| S-Type | immediate, rs2, rs1, funct3, immediate, opcode |

| B-Type | immediate, rs2, rs1, funct3, immediate, opcode |

| U-Type | immediate, rd, opcode |

| J-Type | immediate, rd, opcode |



분기 및 점프 명령어는 현재 명령어 주소와 목적지 주소를 이용하여 상대 오프셋을 계산합니다.



\### 5.4. 출력 파일 생성



변환이 완료되면 결과를 파일로 저장합니다.



\- `.bin`: 변환된 기계어 바이너리

\- `.lst`: 주소와 명령어 및 변환 결과를 확인하기 위한 Listing 파일



바이너리 데이터는 RISC-V의 little-endian 바이트 순서로 저장됩니다.



\## 6. 주요 구현 기능



\- 어셈블리 소스 코드 파싱

\- 레지스터 이름 및 별칭 처리

\- 명령어별 피연산자 분석

\- 즉시값 범위 검사

\- 라벨 및 심볼 주소 관리

\- 섹션별 주소 및 크기 계산

\- RISC-V 명령어 형식에 따른 인코딩

\- 분기 및 점프 주소 계산

\- 바이너리 파일 생성

\- Listing 파일 생성

\- 잘못된 입력에 대한 오류 검출



\## 7. 실행 방법



\### 7.1. 저장소 Clone



```powershell

git clone https://github.com/HealPlease133/RV32IMAssembler.git

cd RV32IMAssembler

```



\### 7.2. 어셈블러 실행



```powershell

python main.py

```



기본 입력 파일은 다음과 같습니다.



```text

examples/test\_basic.s

```



실행 결과는 다음 위치에 생성됩니다.



```text

output/test\_basic.bin

output/test\_basic.lst

```



\### 7.3. 출력 파일 확인



바이너리 파일 확인:



```powershell

Format-Hex .\\output\\test\_basic.bin

```



파일 크기 확인:



```powershell

(Get-Item .\\output\\test\_basic.bin).Length

```



Listing 파일 확인:



```powershell

Get-Content .\\output\\test\_basic.lst

```



\## 8. 테스트 및 검증



검증은 정상 입력과 오류 입력으로 구분하여 진행합니다.



\### 정상 입력 테스트



\- 기본 명령어 변환

\- 레지스터 및 별칭 처리

\- 라벨 주소 계산

\- 분기 및 점프 주소 계산

\- 바이너리 출력

\- Listing 출력



\### 오류 입력 테스트



\- 지원하지 않는 명령어

\- 피연산자 개수 오류

\- 잘못된 레지스터

\- 즉시값 범위 초과

\- 분기 주소 범위 초과



예제 파일 4개와 기본 테스트 파일을 이용한 검증 과정 및 결과는 별도 문서에 정리합니다.



\- \[구현 과정 문서](docs/PROCESS.md)

\- \[테스트 및 검증 결과 문서](docs/RESULT.md)



\## 9. 동작 시연 동영상



아래 영상에서 어셈블러의 동작 과정을 확인할 수 있습니다.



\*\*동영상 링크:\*\*  

https://youtu.be/JXpgEehhFDM



시연 영상에서는 어셈블리 예제를 입력으로 사용하여 어셈블을 진행하고, 생성된 기계어를 실행 환경에 로드하여 실행하는 과정을 확인할 수 있습니다.



\## 10. AI 활용 내역



프로젝트 구현 및 오류 분석 과정에서 AI 도구를 보조적으로 활용하였습니다.



주요 활용 내용은 다음과 같습니다.



\- 어셈블러의 2-Pass 구조 및 구현 방향 검토

\- 명령어 파싱 및 기계어 인코딩 로직 구현 보조

\- 라벨 주소 및 분기 오프셋 계산 관련 오류 분석

\- 잘못된 입력에 대한 테스트 케이스 설계

\- 바이너리 파일 및 Listing 결과 검증 방법 확인



대표적인 활용 프롬프트는 다음과 같습니다.



\*\*초기 구현 관련 프롬프트\*\*



> Python으로 RISC-V RV32IM 어셈블러를 구현하려고 한다. 2-Pass 구조를 사용하여 첫 번째 Pass에서 라벨과 심볼 주소 및 섹션 크기를 계산하고, 두 번째 Pass에서 명령어를 32비트 기계어로 변환하도록 구현한다. 최종 결과는 바이너리 파일과 Listing 파일로 출력한다. 구현 과정을 단계별로 설명해 줘.



\*\*오류 분석 관련 프롬프트\*\*



> 현재 구현한 RV32IM 어셈블러에서 발생한 오류를 분석해 줘. 입력 어셈블리 코드와 실행 결과를 비교하여 문제가 발생한 원인을 설명하고 기존 코드 구조를 최대한 유지하면서 수정할 부분을 알려줘.



\*\*검증 관련 프롬프트\*\*



> 분기 및 점프 명령어의 주소 계산과 인코딩 결과가 올바른지 검증하고 싶다. 라벨 주소, 현재 명령어 주소, 상대 오프셋 및 최종 바이너리 결과를 확인할 수 있는 테스트 방법을 제시해 줘.



AI가 제시한 내용을 그대로 신뢰하지 않고 실제 실행 결과와 바이너리 데이터를 확인하는 과정을 통해 검증하였습니다.



※ 위 프롬프트는 실제 활용 내용을 바탕으로 정리한 대표 예시이며, 모든 대화의 원문을 그대로 옮긴 것은 아닙니다.



\## 11. 제출 자료



| 구분 | 자료 |

|---|---|

| 소스 코드 | `main.py` |

| 프로젝트 설정 | `RV32IMAssembler.pyproj` |

| 테스트 예제 | `examples/` |

| 바이너리 결과 | `output/\*.bin` |

| Listing 결과 | `output/\*.lst` |

| 구현 과정 | `docs/PROCESS.md` |

| 검증 결과 | `docs/RESULT.md` |

| 프로젝트 설명 | `README.md` |

| 동작 시연 | YouTube 동영상 링크 |



\## 12. 마무리



본 프로젝트를 통해 RISC-V RV32IM 아키텍처의 명령어 구조와 기계어 인코딩 과정을 이해하고, 소스 코드 분석부터 주소 계산, 기계어 생성 및 바이너리 출력까지 어셈블러의 전체 동작 과정을 구현하였습니다.



특히 Two-Pass 구조를 통해 라벨과 심볼 주소를 처리하고 명령어 형식에 맞게 기계어를 생성하는 과정을 구현하였습니다.



또한 정상 입력뿐 아니라 잘못된 입력에 대한 오류 검출과 바이너리 결과 확인을 통해 어셈블러의 동작을 검증하였습니다.

