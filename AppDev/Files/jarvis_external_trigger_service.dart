import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'package:flutter/foundation.dart';
import '../core/constants.dart';

/// Foreground-only Node-RED push receiver. Does not perform playback itself.
class JarvisExternalTriggerService {
  JarvisExternalTriggerService({required this.onMorningBriefing});
  final Future<bool> Function(Map<String, dynamic> event) onMorningBriefing;
  WebSocket? _socket;
  StreamSubscription<dynamic>? _subscription;
  Timer? _retry;
  bool _active = false;
  bool _connecting = false;
  final Set<String> _handled = <String>{};

  void start() {
    if (_active) return;
    _active = true;
    unawaited(_connect());
  }

  Future<void> _connect() async {
    if (!_active || _connecting || _socket != null) return;
    _connecting = true;
    try {
      final credentials = base64Encode(utf8.encode(
        '${NodeRedConfig.username}:${NodeRedConfig.password}',
      ));
      final socket = await WebSocket.connect(
        NodeRedConfig.websocketUrl,
        headers: {'Authorization': 'Basic $credentials'},
      ).timeout(const Duration(seconds: 8));
      if (!_active) {
        await socket.close();
        return;
      }
      _socket = socket;
      debugPrint('[JARVIS WS] Connected');
      _subscription = socket.listen(
        (dynamic data) => unawaited(_onMessage(data)),
        onError: (Object error) {
          debugPrint('[JARVIS WS] Error: $error');
          _disconnected();
        },
        onDone: _disconnected,
        cancelOnError: true,
      );
    } catch (error) {
      debugPrint('[JARVIS WS] Connection failed: $error');
      _scheduleRetry();
    } finally {
      _connecting = false;
    }
  }

  Future<void> _onMessage(dynamic data) async {
    if (!_active || data is! String) return;
    try {
      final decoded = jsonDecode(data);
      if (decoded is! Map<String, dynamic> ||
          decoded['type'] != 'morning_briefing_ready') return;
      final id = decoded['eventId'];
      if (id is! String || id.isEmpty || _handled.contains(id)) return;
      final text = decoded['message'] ?? decoded['text'];
      if (text is! String || text.trim().isEmpty) return;
      _handled.add(id); // protect against simultaneous duplicate pushes
      if (_handled.length > 50) {
        _handled.remove(_handled.first);
      }
      final played = await onMorningBriefing(decoded);
      if (played) {
        await _acknowledge(id);
      } else {
        _handled.remove(id); // permit retry after a failed playback
      }
    } catch (error) {
      debugPrint('[JARVIS WS] Invalid event: $error');
    }
  }

  Future<void> _acknowledge(String id) async {
    final client = HttpClient();
    try {
      // Endpoint is served by the same Node-RED HTTP server as the router.
      final router = Uri.parse(NodeRedConfig.baseUrl);
      final endpoint = router.replace(path: '${router.path}/jarvis/morning/ack');
      final request = await client.postUrl(endpoint).timeout(const Duration(seconds: 8));
      final credentials = base64Encode(utf8.encode(
        '${NodeRedConfig.username}:${NodeRedConfig.password}',
      ));
      request.headers.set(HttpHeaders.authorizationHeader, 'Basic $credentials');
      request.headers.contentType = ContentType.json;
      request.write(jsonEncode({'eventId': id, 'played': true}));
      final response = await request.close().timeout(const Duration(seconds: 8));
      await response.drain<void>();
      debugPrint('[JARVIS WS] Playback ACK status: ${response.statusCode}');
      if (response.statusCode < 200 || response.statusCode >= 300) {
        debugPrint('[JARVIS WS] ACK was not accepted by Node-RED');
      }
    } catch (error) {
      debugPrint('[JARVIS WS] Playback ACK failed: $error');
    } finally {
      client.close(force: true);
    }
  }

  void _disconnected() {
    _socket = null;
    _subscription = null;
    if (_active) _scheduleRetry();
  }

  void _scheduleRetry() {
    if (!_active || _retry != null) return;
    _retry = Timer(const Duration(seconds: 5), () {
      _retry = null;
      unawaited(_connect());
    });
  }

  Future<void> stop() async {
    _active = false;
    _retry?.cancel();
    _retry = null;
    await _subscription?.cancel();
    _subscription = null;
    final socket = _socket;
    _socket = null;
    await socket?.close();
  }
}
