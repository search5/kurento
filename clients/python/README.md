kurento_client/
    __init__.py      ← 패키지 진입점 (KurentoClient 등 export)
    client.py        ← KurentoClient (연결, 객체 생성, 이벤트 디스패치)
    jsonrpc.py       ← JsonRpcClient (WebSocket + JSON-RPC 2.0 프로토콜)
    base.py          ← KurentoObject, AbstractBuilder, Event (실제 구현)

  JSON-RPC 프로토콜 구현:
  - create — 원격 객체 생성, object_ref 반환
  - invoke — 원격 메서드 호출
  - release — 원격 객체 해제
  - subscribe / unsubscribe — 이벤트 구독/해제
  - onEvent — 서버 → 클라이언트 이벤트 알림 (비동기 디스패치)

  사용법:
  client = await KurentoClient.create("ws://localhost:8888/kurento")
  pipeline = await client.create_media_pipeline()
  await pipeline.release()
  await client.close()
  
● 전부 통과. 최종 구조:

  clients/python/
    kurento_jsonrpc/              ← 별도 패키지 (Java의 jsonrpc-client/ 대응)
      __init__.py
      client.py                   ← JsonRpcClient, JsonRpcError
    kurento_client/               ← 수동 소스 (Java의 src/main/java/ 대응)
      __init__.py                 ← KurentoClient 등 export
      base.py                     ← KurentoObject, AbstractBuilder, Event
      client.py                   ← KurentoClient (연결, 객체관리, 이벤트)
    templates/                    ← FTL 템플릿
    generated/                    ← 빌드 결과 (Java의 target/ 대응)
      kurento_jsonrpc/            ← merge됨
      kurento_client/             ← 생성 + 수동 merge됨
        __init__.py               ← 생성(auto-import) + 수동(exports) 합침
        base.py, client.py        ← merge됨
        core/, elements/, filters/ ← 생성됨
    Makefile                      ← generate → merge → build
    
clients/jsonrpc-python/
    __init__.py           ← JsonRpcClient, JsonRpcServer 등 export
    client.py             ← JSON-RPC 클라이언트 (Java의 jsonrpc-client/)
    server.py             ← JSON-RPC 서버 (Java의 jsonrpc-server/)
    demo/                 ← 데모 서버 (Java의 jsonrpc-demo-server/)
      __init__.py
      __main__.py         ← python -m kurento_jsonrpc.demo 실행 가능
      server.py           ← 데모 서버 앱 (--host, --port, --verbose)
      echo_handler.py     ← Echo 핸들러 (Java의 EchoJsonRpcHandler 대응)

  실행: uv run python -m kurento_jsonrpc.demo.server --port 8888 -v
