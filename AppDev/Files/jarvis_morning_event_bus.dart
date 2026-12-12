import 'dart:async';
class JarvisMorningEventBus {
  static final StreamController<Map<String, dynamic>> _events =
      StreamController<Map<String, dynamic>>.broadcast();
  static Stream<Map<String, dynamic>> get stream => _events.stream;
  static void publish(Map<String, dynamic> event) => _events.add(event);
}
