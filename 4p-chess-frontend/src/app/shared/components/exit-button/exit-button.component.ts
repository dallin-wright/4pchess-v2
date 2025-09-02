import { Component, EventEmitter, Input, Output, signal, WritableSignal } from '@angular/core';

@Component({
  selector: 'app-exit-button',
  imports: [],
  templateUrl: './exit-button.component.html',
  styleUrl: './exit-button.component.scss'
})
export class ExitButtonComponent {
  @Output() close = new EventEmitter<void>();

  onClose() {
    this.close.emit();
  }
}
